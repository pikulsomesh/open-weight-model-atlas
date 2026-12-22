"""Checks chosen AFTER seeing the result. Usage: python3 -I posthoc.py base_llm_benchmark_eval.csv"""
import sys, numpy as np, pandas as pd
B=["MMLU","ARC-C","HellaSwag","Winograd","XWinograd","GSM8K"]
CODE=["Codegen","CodeLlama","DeepSeek-Coder","DeepSeek-Coder-V2","StarCoder","StarCoder2"]
d=pd.read_csv(sys.argv[1]); d=d[~d["Model Family"].isin(CODE)].dropna(subset=B).reset_index(drop=True)
d["x"]=np.log10(d["Model Size (B)"])
def pts(q,fam):
    g=q.groupby(fam); w=q[["x"]+B]-g[["x"]+B].transform("mean")
    return 100*(w[B].T@w.x)/(w.x@w.x)
rng=np.random.default_rng(0); G=[g for _,g in d.groupby("Model Family")]
for m in (0,1):
    H=[g[g["Model Size (B)"]>=m] for g in G]; H=[h for h in H if len(h)]
    q=pd.concat(H); s=pts(q,q["Model Family"]); sd=q[B].std(ddof=0)*100; S=[]
    for _ in range(1000):
        p=[H[i] for i in rng.integers(len(H),size=len(H))]; c=pd.concat(p,ignore_index=True)
        S.append(pts(c,np.repeat(np.arange(len(p)),[len(z) for z in p]))/(c[B].std(ddof=0)*100))
    S=pd.DataFrame(S); h=S.HellaSwag-S.GSM8K
    print(">=%gB"%m,"points per tenfold",s.round(1).to_dict(),"SD in points",sd.round(1).to_dict())
    print("  HellaSwag minus GSM8K, SD units",round(h.mean(),2),h.quantile([.025,.975]).round(2).tolist())
