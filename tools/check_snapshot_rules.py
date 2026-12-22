"""Check that a released atlas snapshot obeys the atlas data rules (R1-R19).

Usage: python3 tools/check_snapshot_rules.py ATLAS_JSON [--json OUT]
Exit code 1 if a rule has violations; R9, R10, R13, R16, R17, R18 and R19 are report-only (listed, never fail). Rules:
  R1 load-time int8: no torch_dynamic record fits/tight on a tier where its original does not
  R2 unknown size: no record with params_total null; no reference defined by such a model
  R3 GPU speeds: no CPU-model (llama_cpp_cpu) speed on a GPU tier, in records or cells
  R4 license lineage: no rule-derived tier A/B record whose name names a restrictively licensed
     family (Llama, Gemma before Gemma 4) while base_model is empty,
     unless the record's own license or license note already names that family
  R5 low-bit picks: no matrix cell picks a file below MIN_BITS bits per weight (natively low-bit models exempt)
  R6 license inheritance: no rule-derived A/B/C record is more permissive than its declared base model, when
     that base is in the snapshot with a tier other than E
  R7 reference eligibility: every overall or commercial reference has a known weight file (disk_gb) and its
     reference score is neither a self-reported model-card value nor an IFEval run without the chat template
  R8 score dates: no PUBLISHED score is dated with the build date (an unknown evaluation date stays empty)
  R9 size plausibility (report only): a record's (not load-time int8) bits per weight (stored, else disk_gb x 8e9 / params_total) is at
     most 33 outside image and video pipelines (fp32 is 32; more means duplicated weight files or a wrong parameter count) and, for an original record
     that is not natively low-bit, at least 1 (less means an incomplete file list or a wrong parameter count)
  R10 precision-variant lineage (report only): a model named <original>-fp8 / -nvfp4 / -fp4 / -int8 / -int4 / -df11
     whose original is in the snapshot must link to it (base_model), or be cataloged as a file of that model
  R11 file ownership: a quantized file's repository is named after the model (pipeline/variant_match.py; repos
     that carry another name are listed in curated/variant_aliases.yaml or pinned in config/sources.yaml)
  R12 helper files: no record points to a draft head, vision projector, decoder or similar part of a model
  R13 file size against label (report only): a quantized file's bits per weight fits its quantization label
  R14 placeholder dates: no release date is 2022-03-02, the date the Hub gave every repository older than that
  R15 score scale: a score reported as a fraction, cosine, WER or IoU lies in 0-1, and in percent in 0-100
  R16 helper repositories (report only): draft heads, adapters and single parts listed as models
      (pipeline/helper_repos.py)
  R17 stale references (report only): the best-open-model reference of a task rests on a leaderboard whose newest
      score in the atlas is over a year older than the build
  R18 size below the name (report only): the parameter count is under 45% of the size in the model's name, so it
      may cover an adapter, a packed file or one small part (Ultravox 70B was listed at 0.7B)
  R19 parts not counted (report only): the size of a small image, video or music model is not known to cover its text
      encoder and base model: no component folders, and no row in curated/whole_sizes.csv
"""
import argparse
import collections
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from pipeline.common import load_config  # noqa: E402
from pipeline.helper_repos import helper_kind  # noqa: E402
from pipeline import whole_size  # noqa: E402
from pipeline.variant_match import helper_file, plausible_size, same_model  # noqa: E402

MIN_BITS = 3.5
MAX_BPW = 33.0
MIN_BPW_ORIG = 1.0
VARIANT_SUFFIX = re.compile(r"[-_](fp8|nvfp4|fp4|int8|int4|df11)$", re.I)
REPORT_ONLY = {"R9_bits_per_weight_implausible", "R10_precision_variant_unlinked",
               "R13_file_size_label_mismatch", "R16_helper_repository_as_model", "R17_stale_reference",
               "R18_size_below_name", "R19_parts_not_counted"}
BUILD_ERRORS = ("R11_file_of_another_model", "R12_helper_file_as_model", "R14_placeholder_release_date")
UNIT_MAX = {"fraction": 1.0, "cosine": 1.0, "iou": 1.0, "ndcg": 1.0, "percent": 100.0, "points_0_1000": 1000.0}
RESTRICTED_FAMILY = re.compile(r"(^|[^a-z])(llama|gemma)|functiongemma", re.I)

NAME_SIZE = re.compile(r"(?<![a-z0-9.])(\d+(?:[._]\d+)?)b(?![a-z0-9])")


def check(d):
    recs = d["records"]
    by_id = {r["id"]: r for r in recs}
    orig = {}
    for r in recs:
        if r["quant_method"] == "none":
            orig.setdefault(r["model_id"], r)
    out = collections.OrderedDict()

    v = []
    for r in recs:
        if r["quant_method"] != "torch_dynamic":
            continue
        o = orig.get(r["model_id"])
        for t, f in (r.get("compute_fit") or {}).items():
            of = (o or {}).get("compute_fit", {}).get(t, "no")
            if f in ("fits", "tight") and of not in ("fits", "tight"):
                v.append(f"{r['id']} @ {t}")
    out["R1_int8_fit_without_original"] = v

    null = sorted({r["model_id"] for r in recs if r.get("params_total") is None})
    nullset = set(null)
    out["R2_null_params_models"] = null
    out["R2_references_by_null_params"] = [f"{x['sub_area']}/{x['metric']}/{x['frontier']}: {x['model_id']}"
                                           for x in d["references"] if x["model_id"] in nullset]

    v = []
    for r in recs:
        for t, e in (r.get("speed") or {}).items():
            if t.startswith("gpu") and isinstance(e, dict) and e.get("backend") == "llama_cpp_cpu":
                v.append(f"record {r['id']} @ {t}")
    for c in d["cells"]:
        s = c.get("speed") or {}
        if c["compute_tier"].startswith("gpu") and s.get("backend") == "llama_cpp_cpu":
            v.append(f"cell {c['sub_area']}/{c['model_id']} @ {c['compute_tier']}")
    out["R3_cpu_speed_on_gpu_tier"] = v

    v = sorted({r["model_id"] for r in recs
                if r.get("license_tier") in ("A", "B") and not r.get("base_model")
                and r.get("license_decision") != "curated"
                and RESTRICTED_FAMILY.search(r["model_id"].split("/")[-1])
                and not re.search(r"gemma-?4", r["model_id"], re.I)
                and not re.match(r"(LicenseRef-)?(llama|gemma)", r.get("license_id") or "", re.I)
                and "Also built from" not in (r.get("license_treatment_note") or "")})
    out["R4_license_lineage_suspects"] = v

    v = []
    for c in d["cells"]:
        b = by_id.get(c.get("best_variant_id") or "")
        if b and c.get("feasibility") in ("fits", "tight") and not b.get("native_low_bit"):
            bits = b.get("bits_per_weight") or b.get("quant_bits")
            if bits is not None and bits < MIN_BITS:
                v.append(f"{c['sub_area']}/{c['model_id']} @ {c['compute_tier']}: {b['quant_type']}")
    out["R5_low_bit_picks"] = v

    rank = {"A": 0, "B": 1, "C": 2, "D": 3, "E": 4}
    v = []
    for r in orig.values():
        p = orig.get(r.get("base_model") or "")
        if p and r.get("license_decision") == "rule" and r.get("license_tier") in ("A", "B", "C") \
                and p.get("license_tier") not in (None, "E") \
                and rank[p["license_tier"]] > rank[r["license_tier"]]:
            v.append(f"{r['model_id']} ({r['license_tier']}) < base {p['model_id']} ({p['license_tier']})")
    out["R6_more_permissive_than_base"] = sorted(v)

    v = []
    for x in d["references"]:
        if x.get("frontier") not in ("overall", "commercial"):
            continue
        o = orig.get(x["model_id"])
        sc = ((o or {}).get("raw_scores") or {}).get(x["metric"]) or {}
        st = (sc.get("settings") or "")
        if o is None or o.get("disk_gb") is None:
            v.append(f"{x['sub_area']}/{x['metric']}/{x['frontier']}: {x['model_id']} has no known weight file")
        elif st.startswith("self-reported"):
            v.append(f"{x['sub_area']}/{x['metric']}/{x['frontier']}: {x['model_id']} self-reported")
        elif x["metric"] == "ifeval" and "chat template off" in st:
            v.append(f"{x['sub_area']}/{x['metric']}/{x['frontier']}: {x['model_id']} IFEval without chat template")
    out["R7_reference_eligibility"] = v

    built = str(d.get("generated_at") or "")[:10]
    v = []
    for r in recs:
        if r["quant_method"] != "none":
            continue
        for m, sc in (r.get("raw_scores") or {}).items():
            if sc.get("evidence_level") == "PUBLISHED" and str(sc.get("as_of") or "")[:10] == built:
                v.append(f"{r['model_id']} {m}")
    out["R8_published_score_dated_at_build"] = v

    v = []
    for r in recs:
        if r["quant_method"] == "torch_dynamic":    # load-time variant: no file of its own (disk is the original's)
            continue
        p, disk = r.get("params_total"), r.get("disk_gb")
        bpw = r.get("bits_per_weight")
        if bpw is None and p and disk:
            bpw = disk * 8e9 / p
        if bpw is None:
            continue
        if bpw > MAX_BPW and r["area"] in ("image_generation", "video"):
            continue    # the files include text encoders and VAE, the parameter count only the denoiser
        if bpw > MAX_BPW:
            v.append(f"{r['id']}: {bpw:.2f} bits/weight ({disk} GB, {(p or 0) / 1e9:.3g}B params)")
        elif r["quant_method"] == "none" and not r.get("native_low_bit") and bpw < MIN_BPW_ORIG:
            v.append(f"{r['id']}: {bpw:.2f} bits/weight ({disk} GB, {(p or 0) / 1e9:.3g}B params)")
    out["R9_bits_per_weight_implausible"] = v

    model = {}
    for r in recs:
        model.setdefault(r["model_id"], r)
    low = {mid.lower(): mid for mid in model}
    v = []
    for mid, r in sorted(model.items()):
        m = VARIANT_SUFFIX.search(mid)
        if not m:
            continue
        o = low.get(mid[:m.start()].lower())
        if o is None or o == mid:
            # same model name under another organization (e.g. DFloat11/X-DF11 for Org/X)
            name = mid.split("/")[-1][:m.start() - len(mid)]
            o = next((x for x in model if x != mid and x.split("/")[-1].lower() == name.lower()), None)
        bm = r.get("base_model") or ""
        if o is not None and bm != o and bm.split("/")[-1].lower() != o.split("/")[-1].lower():
            v.append(f"{mid} -> {o} (base_model: {r.get('base_model')})")
    out["R10_precision_variant_unlinked"] = v

    pinned = set(load_config("sources.yaml")["hf_inventory"]["variants"].get("gguf_repo_overrides") or {})
    owner, helper, size, scale = {}, [], [], []
    for r in recs:
        mid, repo = r["model_id"], r["variant_repo_id"]
        if repo != mid and mid not in pinned and (mid, repo) not in owner:
            owner[(mid, repo)] = same_model(mid, repo)
        if repo != mid and r.get("variant_file") and helper_file(r["variant_file"], mid):
            helper.append(f"{r['id']}: {r['variant_file']}")
        if repo != mid and not plausible_size(r.get("bits_per_weight"), r.get("quant_bits"), r["area"] == "text"):
            size.append(f"{r['id']}: {r['bits_per_weight']} bits/weight for {r.get('quant_type')}")
        for m, sc in (r.get("raw_scores") or {}).items():
            top = UNIT_MAX.get(sc.get("unit"))
            if r["quant_method"] == "none" and top and not 0 <= sc["value"] <= top:
                scale.append(f"{mid} {m} = {sc['value']} {sc['unit']}")
    out["R11_file_of_another_model"] = [f"{a} -> {b}" for (a, b), ok in owner.items() if not ok]
    out["R12_helper_file_as_model"] = helper
    out["R13_file_size_label_mismatch"] = size
    out["R14_placeholder_release_date"] = sorted({r["model_id"] for r in recs if r.get("release_date") == "2022-03-02"})
    out["R15_score_out_of_scale"] = scale
    out["R16_helper_repository_as_model"] = sorted(m for m in {r["model_id"] for r in recs} if helper_kind(m))
    newest = collections.defaultdict(str)
    for r in recs:
        for metric, sc in (r.get("raw_scores") or {}).items():
            newest[metric] = max(newest[metric], sc.get("as_of") or "")
    built = str(d.get("generated_at") or max(newest.values(), default=""))[:10]
    limit = f"{int(built[:4]) - 1}{built[4:]}" if built else ""
    out["R17_stale_reference"] = sorted({f"{x['sub_area']} {x['metric']}: newest score {newest[x['metric']] or 'undated'}"
                                         for x in d.get("references") or [] if newest[x["metric"]] < limit})
    out["R18_size_below_name"] = sorted({f"{r['model_id']} {r['params_total'] / 1e9:.2f}B" for r in recs
                                         if r.get("params_total") and not helper_kind(r["model_id"])
                                         and r["params_total"] < 0.45e9 * max((float(x.replace("_", ".")) for x in
                                             NAME_SIZE.findall(r["model_id"].split("/")[-1].lower())), default=0)})
    known = whole_size.curated_sizes()
    out["R19_parts_not_counted"] = sorted({f"{r['sub_area']} {r['model_id']}" for r in recs
                                           if r.get("role") == "edge" and whole_size.is_pipeline_task(r["sub_area"])
                                           and r["model_id"] not in known and not helper_kind(r["model_id"])
                                           and whole_size.NOTE not in (orig.get(r["model_id"], r).get("notes") or "")})
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("atlas")
    ap.add_argument("--json")
    a = ap.parse_args()
    d = json.load(open(a.atlas))
    res = check(d)
    bad = 0
    for k, v in res.items():
        print(f"{k}: {len(v)}" + (" (report only)" if k in REPORT_ONLY else ""))
        for x in v[:5]:
            print(f"    {x}")
        if k not in REPORT_ONLY:
            bad += len(v)
    if a.json:
        json.dump({k: v for k, v in res.items()}, open(a.json, "w"), indent=1)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
