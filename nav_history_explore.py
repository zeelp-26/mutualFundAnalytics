import pandas as pd

df = pd.read_excel("data/raw/02_nav_history.xlsx")

print(df.columns)
print(df.head())
print(df.shape)