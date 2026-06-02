import pandas as pd

df = pd.read_excel(
    "data/raw/01_fund_master.xlsx"
)

print(df.columns)

print(df.head())