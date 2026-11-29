import pandas as pd
df=pd.read_csv(r'C:\Users\10086185\The_Nations_Battery\data\population_state.csv')
print(df.shape)
print(df.columns.tolist())
print(df.head(3))
print(df['date'].min(), df['date'].max())
