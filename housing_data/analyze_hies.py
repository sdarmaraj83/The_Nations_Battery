import pandas as pd

# Load HIES district data
hies = pd.read_parquet('C:/Users/10086185/The_Nations_Battery/housing_data/hies_district.parquet')
print('=== HIES DISTRICT ===')
print(f'Shape: {hies.shape}')
print(f'Columns: {list(hies.columns)}')
print(f'Date range: {hies["date"].min()} to {hies["date"].max()}')
print(f'States: {hies["state"].nunique()}')
print(f'Districts: {hies["district"].nunique()}')
print()
print(hies.head(10).to_string())
print()
print(hies.dtypes)
print()
print(hies.describe())