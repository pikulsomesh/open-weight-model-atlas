"""Errors a kit user can act on: what went wrong, in plain words, and what to do next."""
from __future__ import annotations

import importlib.util
import shutil
from pathlib import Path

TASK = {
    "text.chat": "chat", "text.reasoning": "maths and logic", "text.coding": "code", "text.summarization": "summaries",
    "speech.asr": "turning speech into text", "speech.tts": "reading text aloud", "vision.vqa": "questions about photos",
    "vision.caption": "describing photos", "vision.ocr_document": "reading documents", "imagegen.t2i": "making pictures",
    "video.i2v": "animating pictures", "video.t2v": "making clips",
}
# One package per group that is only present once `atlas-local add <group>` has run.
EXTRA_NEEDS = {"speech": ["kittenml", "onnxruntime"], "images": ["torch", "diffusers"], "video": ["torch", "diffusers", "sentencepiece"]}


class KitError(RuntimeError):
    """A message that can be shown to the user as it is."""


def task_name(route: str) -> str:
    return TASK.get(route, route)


def missing_extra(extra: str | None) -> bool:
    return any(importlib.util.find_spec(m) is None for m in EXTRA_NEEDS.get(extra or "", []))


def check_extra(spec) -> None:
    if missing_extra(spec.extra):
        what = {"speech": "Reading text aloud", "images": "Making pictures", "video": "Making clips"}[spec.extra]
        raise KitError(f"{what} needs extra packages that are not installed. Stop the kit with Ctrl-C, run "
                       f"./kit/atlas-local add {spec.extra} and start it again.")


def check_disk(folder: Path, need_gb: float, name: str) -> None:
    while not folder.exists():
        folder = folder.parent
    free = shutil.disk_usage(folder).free / 1e9
    if free < need_gb + 1:
        raise KitError(f"Not enough disk space for {name}: it needs about {need_gb:.1f} GB and {free:.1f} GB is free in {folder}. "
                       "Free some space, or keep models on another disk by setting ATLAS_LOCAL_HOME.")


def no_model(kit, route: str) -> str:
    """Why a step has no model."""
    chain = kit.chain(route)
    if not chain:
        return kit.missing.get(route) or f"This kit has no model for {task_name(route)}."
    need = min(max(m.mem_gb for m in kit.stages(e)) for e in chain)
    return (f"No model for {task_name(route)} fits this computer: the smallest one needs about {need:.1f} GB of memory and "
            f"the kit can use {kit.usable_gb:.1f} GB.")


def explain(e: Exception, spec=None) -> str:
    """Turn a worker or download failure into one or two plain sentences."""
    if isinstance(e, KitError):
        return str(e)
    name, kind, text = getattr(spec, "name", "the model"), type(e).__name__, str(e)
    low = f"{kind} {text}".lower()
    if "llama-server not found" in low:
        return "llama.cpp is not installed, and the kit needs it to run text and photo models. Run ./kit/atlas-local setup."
    if "no space left" in low:
        return f"The disk is full, so {name} could not be saved. Free some space and ask again."
    if any(k in low for k in ("gatedrepo", "401 client", "403 client", "access to model")):
        return (f"{name} asks you to accept its license first. Open https://huggingface.co/{getattr(spec, 'hf_id', '')}, accept it, "
                "then set HF_TOKEN to your Hugging Face token and start the kit again.")
    if any(k in low for k in ("connectionerror", "connecterror", "connecttimeout", "proxyerror", "name resolution", "max retries",
                              "localentrynotfound", "offline", "cannot reach", "sslerror")):
        return (f"{name} could not be downloaded, because huggingface.co cannot be reached. Check your internet connection and "
                "ask again. Models that are already downloaded keep working offline.")
    if any(k in low for k in ("repositorynotfound", "entrynotfound", "404 client")) or kind == "FileNotFoundError":
        return (f"The files for {name} are no longer where the atlas found them. Run git pull, then ./kit/atlas-local profile, "
                f"for an up-to-date list. ({text[:160]})")
    if any(k in low for k in ("out of memory", "failed to allocate", "cannot allocate", "bad_alloc", "signal 9", "sigkill")):
        return f"{name} ran out of memory. Close other programs, or pick a smaller model for this task."
    if "timed out" in low or "timeout" in low:
        return f"{name} took too long to answer and was stopped. A shorter request may work."
    last = next((x.strip() for x in reversed(text.splitlines()) if x.strip()), "")
    return f"{name} stopped with an error: {last[:240] or kind}"
