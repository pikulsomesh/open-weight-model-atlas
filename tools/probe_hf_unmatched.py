"""One-off probe (paper Table x-recall): do the unmatched leaderboard models that beat a reference have
downloadable open weights on the Hub, and does the 9B GPQA model have a file that fits 16 GB? Logs only."""
import os

from huggingface_hub import HfApi

QUERIES = ["MiMo-V2.6-Pro", "MiMo-V2.6", "Kimi-K3", "Kimi-K3.1", "GLM-5.3-Flash", "GLM-5.3", "InternVL3-78B", "Qwen3.5-9B"]
api = HfApi(token=os.environ.get("HF_TOKEN") or None)
for q in QUERIES:
    print(f"=== query {q}")
    try:
        ms = list(api.list_models(search=q, sort="downloads", direction=-1, limit=8))
    except Exception as e:  # noqa: BLE001
        print("  search failed:", e)
        continue
    if not ms:
        print("  no repos")
    for m in ms:
        try:
            info = api.model_info(m.id, files_metadata=True)
            files = info.siblings or []
            w = [f for f in files if f.rfilename.endswith((".safetensors", ".gguf", ".bin"))]
            tot = sum((f.size or 0) for f in w) / 1e9
            ggufs = sorted(((f.size or 0) / 1e9, f.rfilename) for f in files if f.rfilename.endswith(".gguf"))
            st = info.safetensors.total / 1e9 if getattr(info, "safetensors", None) and info.safetensors.total else None
            lic = (info.card_data or {}).get("license") if info.card_data else None
            print(f"  {m.id} | gated={info.gated} | weight files={len(w)} | {tot:.1f} GB | params(B)={st} | "
                  f"license={lic} | downloads={info.downloads}")
            for gb, name in ggufs[:6]:
                print(f"      gguf {gb:.2f} GB {name}")
        except Exception as e:  # noqa: BLE001
            print(f"  {m.id} | info failed: {e}")
