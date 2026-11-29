import pandas as pd
df=pd.read_csv(r'C:\Users\10086185\The_Nations_Battery\data\population_state.csv')
df=df[(df.sex=='both')&(df.age=='overall')&(df.ethnicity=='overall')]
last=df[df.date=='2026-01-01']
print(last[['state','population']].sort_values('population',ascending=False).to_string(index=False))
