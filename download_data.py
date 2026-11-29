import pandas as pd
import os

OUT = r"C:\Users\10086185\The_Nations_Battery\data"
os.makedirs(OUT, exist_ok=True)

datasets = {
    "cpi_state": "https://storage.dosm.gov.my/cpi/cpi_2d_state.parquet",
    "cpi_state_inflation": "https://storage.dosm.gov.my/cpi/cpi_2d_state_inflation.parquet",
    "formal_wages_state": "https://storage.dosm.gov.my/labour/formal_wages_state.parquet",
    "wages_state": "https://storage.dosm.gov.my/labour/wages_state.parquet",
    "opr_decisions": "https://data.bnm.gov.my/dataset/opr_decisions.parquet",
    "interest_rates_monthly": "https://data.bnm.gov.my/dataset/interest_rates_monthly.parquet",
}

for name, url in datasets.items():
    try:
        df = pd.read_parquet(url)
        path = os.path.join(OUT, f"{name}.parquet")
        df.to_parquet(path, index=False)
        print(f"=== {name} ===")
        print("shape:", df.shape)
        print("columns:", list(df.columns))
        print(df.head(3).to_string())
        print("dtypes:")
        print(df.dtypes)
        print(f"saved -> {path}\n")
    except Exception as e:
        print(f"=== {name} FAILED ===")
        print(e, "\n")
