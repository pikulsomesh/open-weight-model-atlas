import glob, pandas as pd, numpy as np, os
from pathlib import Path
REPO=Path(os.environ.get("ATLAS_REPO", Path.home()/"atlas"))
def load():
    d=pd.concat([pd.read_csv(f,dtype=str).assign(src=Path(f).name) for f in sorted(glob.glob(str(REPO/"bench/results/2026*.csv")))])
    d=d[d.status=="ok"].copy()
    for c in ("value_mean","value_std","params_b","file_size_bytes","n_repeats"): d[c]=pd.to_numeric(d[c],errors="coerce")
    d["org"]=d.model_id
    return d[d.value_mean>0]
