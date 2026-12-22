"""Which Hub repositories are helpers rather than models.

A draft head only speeds up another model, a LoRA or ControlNet only changes one, and a VAE,
codec or vocoder is one part of one. They carry the task tag of the model they belong to, so
the tag listings let them in, and a 0.5 GB draft head then looks like a very small language model.

Two layers: curated/helper_repos.yaml names the ones already in the catalog, and `helper_kind`
recognises new ones from the repository name. The `keep` list there wins over both.
"""
from __future__ import annotations

import re
from functools import lru_cache

from pipeline.common import CURATED, load_yaml

RULES = [
    ("draft", re.compile(r"d-?flash2?(?![a-z])|dspark|dspine|eagle-?3|eagle-frspec|speculator|-draft(?![a-z])"
                         r"|aurora-spec|ubtree|-mtpv\d|^gemma-4-.*-assistant$", re.I)),
    ("addon", re.compile(r"controlnet|ip-adapter|t2i-adapter|motion-(?:adapter|lora)|ic-?lora"
                         r"|(?:^|[-_])loras?(?:$|[-_])|[-_]mntp$", re.I)),
    ("part", re.compile(r"(?:^|[-_])(?!no)[a-z]*(?:vae|codec)2?(?=$|[-_])(?!-?(?:inpaint|swapped))|vocos|bigvgan|hifigan"
                        r"|tts-tokenizer|small-decoder|text[-_]encoders?(?:$|[-_])", re.I)),
]


@lru_cache(maxsize=1)
def _curated() -> tuple[dict[str, str], frozenset[str], bool]:
    y = load_yaml(CURATED / "helper_repos.yaml")
    listed = {m: kind for kind, ids in y["helpers"].items() for m in ids}
    return listed, frozenset(y.get("keep", [])), bool(y.get("drop_listed"))


def listed_helpers() -> dict[str, str]:
    """Repository id -> kind, for the helpers named in curated/helper_repos.yaml."""
    return dict(_curated()[0])


def helper_kind(model_id: str) -> str | None:
    """'draft', 'addon' or 'part' when the repository is a helper, else None."""
    listed, keep, _ = _curated()
    if model_id in keep:
        return None
    if model_id in listed:
        return listed[model_id]
    name = model_id.split("/")[-1]
    return next((kind for kind, rx in RULES if rx.search(name)), None)


def refused(model_id: str, in_catalog: bool) -> bool:
    """True when ingest must leave the repository out. One that is already in the catalog leaves
    only when it is named in the curated list and the owner has approved it (`drop_listed`)."""
    listed, _, drop = _curated()
    if in_catalog:
        return drop and model_id in listed
    return helper_kind(model_id) is not None
