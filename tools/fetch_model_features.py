"""What each model says it can do: tool calling, thinking mode, structured output.

Reads the Hugging Face Hub entry of every atlas model that answers in text (CHAT_TASKS; one call each:
chat template and tags) and writes data/features/model_features.json, which tools/build_model_links.py hands to the
model pages. Everything here is PUBLISHED: a claim by the model's own files, not a test of how well
it works. Rules (docs/model_features.md):
  tools     true  = the chat template uses the caller's `tools` list, or a tag says so
            false = there is a chat template and nothing in its code is about tools
            null  = no chat template, or one that only handles tool calls and results without
                    taking a list of tools (shown as "not stated")
  thinking  "switch" = the template has an on/off setting; "yes" = it handles <think> blocks; else null
  json      true  = the template takes a JSON schema / response format, or a tag says so; else null
Languages are read by tools/language_claims.py, not here.
Runs on GitHub runners only (.github/workflows/model-features.yml): the cloud sandbox cannot reach the Hub.
    python tools/fetch_model_features.py [--limit N] [--max-age-days 30] [--out data/features/model_features.json]
"""
import argparse
import datetime as dt
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HF = "https://huggingface.co"
OUT = ROOT / "data" / "features" / "model_features.json"

JINJA = re.compile(r"\{%.*?%\}|\{\{.*?\}\}", re.S)
TOOLS_KEY = re.compile(r"(['\"])tools\1")  # message["tools"], as in Phi-4-mini: the list sits in a message
LITERAL = re.compile(r"'(?:\\.|[^'\\])*'|\"(?:\\.|[^\"\\])*\"", re.S)
# Main tasks whose models are used through a chat template. The others (image generation, speech, search...) are not read.
CHAT_TASKS = {"text.chat", "text.summarization", "multimodal.generalist", "vision.vqa", "vision.ocr_document",
              "video.understanding", "audio.understanding"}
TOOL_TAGS = {"function-calling", "function calling", "tool-use", "tool-calling", "tool calling", "function_calling"}
JSON_TAGS = {"structured-output", "structured-outputs", "json-mode", "json-schema", "structured output"}


def template_of(d: dict) -> str | None:
    """The model's chat template as one text (some repos name several, e.g. default and tool_use)."""
    cfg = d.get("config") or {}
    for t in (cfg.get("chat_template_jinja"), (cfg.get("tokenizer_config") or {}).get("chat_template"),
              (d.get("gguf") or {}).get("chat_template")):
        if isinstance(t, list):
            t = "\n".join(str(x.get("template") or "") for x in t if isinstance(x, dict))
        if isinstance(t, str) and t.strip():
            return t
    return None


def features(d: dict) -> dict:
    """Hub entry -> feature flags, with `from` naming where each stated one was read."""
    tpl = template_of(d)
    # Names used by the template's code; quoted text is dropped so a prompt that mentions tools does not count.
    found = JINJA.findall(tpl or "")
    blocks, code = " ".join(found), " ".join(LITERAL.sub("''", b) for b in found)
    names = set(re.findall(r"[A-Za-z_]\w*", code))
    tags = {str(t).lower() for t in d.get("tags") or []}
    src = {}
    if tpl is None:
        tools = None
    elif "tools" in names or TOOLS_KEY.search(blocks):
        tools = True
    else:
        tools = None if re.search(r"tool_calls|tool_call_id|(['\"])tool\1", blocks) else False
    if tools:
        src["tools"] = "template"
    elif tags & TOOL_TAGS:
        tools, src["tools"] = True, "tags"
    thinking = None
    if names & {"enable_thinking", "thinking", "reasoning_effort", "thinking_budget"}:
        thinking = "switch"
    elif tpl and "<think>" in tpl:
        thinking = "yes"
    if thinking:
        src["thinking"] = "template"
    js = None
    if names & {"response_format", "json_schema"}:
        js, src["json"] = True, "template"
    elif tags & JSON_TAGS:
        js, src["json"] = True, "tags"
    return {"tools": tools, "thinking": thinking, "json": js, "from": src}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--atlas", default=str(ROOT / "site" / "data" / "atlas.json"))
    ap.add_argument("--out", default=str(OUT))
    ap.add_argument("--limit", type=int, default=0, help="most models to read in this run (0 = all due)")
    ap.add_argument("--max-age-days", type=int, default=30, help="read a model again after this many days")
    a = ap.parse_args()
    sys.path.insert(0, str(ROOT))
    from pipeline.common import Http

    ids = sorted({r["model_id"] for r in json.loads(Path(a.atlas).read_text())["records"]
                  if r["sub_area"] in CHAT_TASKS})
    out = Path(a.out)
    old = json.loads(out.read_text())["models"] if out.exists() else {}
    today = dt.date.today()
    stale = (today - dt.timedelta(days=a.max_age_days)).isoformat()
    due = [m for m in ids if old.get(m, {}).get("read", "") <= stale]
    due.sort(key=lambda m: old.get(m, {}).get("read", ""))  # never read first, then oldest
    due = due[:a.limit] if a.limit else due
    http = Http(token=os.environ.get("HF_TOKEN"), min_interval_s=0.1)
    params = [("expand[]", x) for x in ("config", "gguf", "tags")]
    models = {m: old[m] for m in ids if m in old}  # models that left the atlas are dropped
    missed = 0
    for m in due:
        d = http.get_json(f"{HF}/api/models/{m}", params=params)
        if not isinstance(d, dict) or "id" not in d:
            missed += 1  # gone or gated: keep what was read before, try again next time
            continue
        models[m] = {**features(d), "read": today.isoformat()}
    if due and missed > len(due) / 2:
        sys.exit(f"{missed} of {len(due)} models could not be read; nothing written")
    out.parent.mkdir(parents=True, exist_ok=True)
    rows = ",\n".join(f"{json.dumps(m)}:{json.dumps(models[m], separators=(',', ':'))}" for m in sorted(models))
    out.write_text('{"evidence_level":"PUBLISHED","models":{\n' + rows + "\n}}\n")
    n = len(models)
    print(f"read {len(due) - missed} of {len(due)} due ({missed} not readable); {n} of {len(ids)} text-answering models covered; "
          f"tools stated by {sum(x['tools'] is True for x in models.values())}, "
          f"thinking by {sum(bool(x['thinking']) for x in models.values())}, "
          f"JSON by {sum(bool(x['json']) for x in models.values())}")


if __name__ == "__main__":
    main()
