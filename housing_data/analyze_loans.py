import pandas as pd

# Load BNM loans data
loans = pd.read_parquet('C:/Users/10086185/The_Nations_Battery/housing_data/loans_purpose_monthly.parquet')
print('=== BNM LOANS PURPOSE MONTHLY ===')
print(f'Shape: {loans.shape}')
print(f'Columns: {list(loans.columns)}')
print()
print(loans.head(20).to_string())
print()
print(loans.dtypes)
print()
print('Unique purposes:')
print(loans['purpose'].unique())