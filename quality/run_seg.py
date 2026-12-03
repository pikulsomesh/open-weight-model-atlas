"""Segmentation quality.

  ade20k_miou    semantic models trained on ADE20K-150: mIoU over 150 classes on 500 fixed
                 validation images, single scale, the model processor's default resize,
                 logits resized to the original image; label 0 ("other") ignored.
  coco_box_miou  promptable models (SAM, SAM 2.1, SAM 3 tracker): one ground-truth box prompt per
                 instance, single-mask output, mean mask IoU over 500 fixed COCO val2017 instances.
"""
from __future__ import annotations

import argparse
import time
from collections import defaultdict
from pathlib import Path

from quality.common import Result, bootstrap_ci, env_versions, int8_dynamic, load_manifest, mean_ci, torch_setup

CANON_ADE = "ade20k_val;n={n};seed={seed};single_scale;processor_default"
CANON_COCO = "coco_val2017_instances;n={n};seed={seed};gt_box_prompt;single_mask"
N_CLS = 150


def ade_eval(model_id: str, handler: str, int8: bool, d: Path, items: list, log):
    import numpy as np
    from PIL import Image

    torch = torch_setup()
    from transformers import AutoImageProcessor

    proc = AutoImageProcessor.from_pretrained(model_id)
    if handler == "mask2former":
        from transformers import AutoModelForUniversalSegmentation as M
    else:
        from transformers import AutoModelForSemanticSegmentation as M
    model = M.from_pretrained(model_id).eval()
    if int8:
        model = int8_dynamic(model)
    inter, union = [], []
    for k, it in enumerate(items):
        img = Image.open(d / it["image"]).convert("RGB")
        gt = np.array(Image.open(d / it["label"])).astype(np.int64)
        with torch.inference_mode():
            out = model(**proc(images=img, return_tensors="pt"))
        pred = proc.post_process_semantic_segmentation(out, target_sizes=[gt.shape])[0].numpy().astype(np.int64) + 1
        valid = gt > 0
        p, g = pred[valid], gt[valid]
        i_ = np.bincount(g[p == g] - 1, minlength=N_CLS)[:N_CLS]
        a_p = np.bincount(p - 1, minlength=N_CLS)[:N_CLS]
        a_g = np.bincount(g - 1, minlength=N_CLS)[:N_CLS]
        inter.append(i_)
        union.append(a_p + a_g - i_)
        if k % 50 == 0:
            log(f"ade {k}/{len(items)}")
    inter, union = np.stack(inter), np.stack(union)

    def miou(idx):
        I, U = inter[list(idx)].sum(0), union[list(idx)].sum(0)
        m = U > 0
        return float((I[m] / U[m]).mean())
    per = [{"id": it["id"], "agg_iou": round(float(inter[k].sum() / max(1, union[k].sum())), 4)}
           for k, it in enumerate(items)]
    return miou(range(len(items))), bootstrap_ci(len(items), miou), per


def coco_eval(model_id: str, handler: str, int8: bool, d: Path, items: list, log):
    import numpy as np
    from PIL import Image
    from pycocotools import mask as mu

    torch = torch_setup()
    if handler == "sam":
        from transformers import SamModel as M, SamProcessor as P
    elif handler == "samhq":
        from transformers import SamHQModel as M, SamHQProcessor as P
    elif handler == "sam2":
        from transformers import Sam2Model as M, Sam2Processor as P
    elif handler == "sam3_tracker":
        from transformers import Sam3TrackerModel as M, Sam3TrackerProcessor as P
    else:
        raise ValueError(handler)
    proc, model = P.from_pretrained(model_id), M.from_pretrained(model_id).eval()
    if int8:
        model = int8_dynamic(model)
    by_img = defaultdict(list)
    for it in items:
        by_img[it["image"]].append(it)
    ious = {}
    for k, (im, its) in enumerate(sorted(by_img.items())):
        img = Image.open(d / im).convert("RGB")
        boxes = [[float(x) for x in it["box_xyxy"]] for it in its]
        inputs = proc(images=img, input_boxes=[boxes], return_tensors="pt")
        with torch.inference_mode():
            out = model(**inputs, multimask_output=False)
        if handler in ("sam", "samhq"):
            masks = proc.image_processor.post_process_masks(out.pred_masks, inputs["original_sizes"],
                                                            inputs["reshaped_input_sizes"])[0]
        else:
            masks = proc.post_process_masks(out.pred_masks, inputs["original_sizes"])[0]
        masks = masks.reshape(len(its), -1, *masks.shape[-2:])[:, 0].numpy().astype(bool)
        for it, pm in zip(its, masks):
            rle = mu.merge(mu.frPyObjects(it["segmentation"], it["height"], it["width"]))
            gm = mu.decode(rle).astype(bool)
            u = np.logical_or(pm, gm).sum()
            ious[it["id"]] = float(np.logical_and(pm, gm).sum() / u) if u else 0.0
        if k % 50 == 0:
            log(f"coco image {k}/{len(by_img)}")
    vals = [ious[it["id"]] for it in items]
    m, ci = mean_ci(vals)
    return m, ci, [{"id": it["id"], "iou": round(ious[it["id"]], 4), "category": it["category"]} for it in items]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--model-id", required=True)
    ap.add_argument("--handler", required=True, help="semantic|mask2former (ADE) or sam|sam2|sam3_tracker (COCO)")
    ap.add_argument("--data", default="qdata")
    ap.add_argument("--out", required=True)
    ap.add_argument("--variants", default="original")
    ap.add_argument("--record-ids", default="")
    ap.add_argument("--limit", type=int, default=0)
    a = ap.parse_args()
    ade = a.handler in ("semantic", "mask2former")
    d = Path(a.data) / ("seg_ade" if ade else "seg_coco")
    man = load_manifest(d)
    items = man["items"][: a.limit or None]
    res = Result(a.out, "seg", a.model_id)
    res.data["env"] = env_versions(["torch", "transformers", "pycocotools"])
    variants = a.variants.split(",")
    rids = a.record_ids.split(",") if a.record_ids else [f"{a.model_id}::{v}" for v in variants]
    for v, rid in zip(variants, rids):
        try:
            t0 = time.time()
            fn = ade_eval if ade else coco_eval
            val, ci, per = fn(a.model_id, a.handler, v == "int8dyn", d, items, lambda s: print(f"[{v}] {s}", flush=True))
            prec = "int8dyn" if v == "int8dyn" else "fp32"
            canon = (CANON_ADE if ade else CANON_COCO).format(**man["spec"])
            res.add(model_id=a.model_id, metric="ade20k_miou" if ade else "coco_box_miou", value=val, unit="iou",
                    higher_is_better=True, settings=f"{canon};{prec}" + (f";limit={a.limit}" if a.limit else ""),
                    n=len(items), ci95=ci, record_id=rid, precision=prec,
                    extra={"handler": a.handler, "eval_wall_s": round(time.time() - t0, 1)}, items=per)
        except Exception as e:  # noqa: BLE001
            res.error(f"{a.model_id}:{v}", e)
    return 0 if res.data["rows"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
