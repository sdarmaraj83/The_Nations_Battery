import pandas as pd
import os
import requests

OUT = r"C:\Users\10086185\The_Nations_Battery\data"
os.makedirs(OUT, exist_ok=True)
HDR = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) KiloResearch/1.0"}

datasets = {
    "opr_decisions": "https://data.bnm.gov.my/dataset/opr_decisions.parquet",
    "interest_rates_monthly": "https://data.bnm.gov.my/dataset/interest_rates_monthly.parquet",
}

for name, url in datasets.items():
    try:
        r = requests.get(url, headers=HDR, timeout=60)
        print(f"=== {name} HTTP {r.status_code} len={len(r.content)} ===")
        path = os.path.join(OUT, f"{name}.parquet")
        open(path, "wb").write(r.content)
        df = pd.read_parquet(path)
        print("shape:", df.shape)
        print("columns:", list(df.columns))
        print(df.head(5).to_string())
        print(df.dtypes)
        print(f"saved -> {path}\n")
    except Exception as e:
        print(f"=== {name} FAILED ===")
        print(e, "\n")
