import pandas as pd

df = pd.read_csv("HR-Employee-Attrition-synth.csv")

print("Shape:", df.shape)
print("\nColumns & dtypes:")
print(df.dtypes)
print("\nMissing values (total):", int(df.isna().sum().sum()))
print("\nTarget balance:")
print(df["Attrition"].value_counts())
print("\nConstant columns (drop candidates):")
const = [c for c in df.columns if df[c].nunique() <= 1]
print(const)
print("\nFirst 3 rows:")
print(df.head(3).T)