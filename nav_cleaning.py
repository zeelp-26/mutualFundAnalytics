import pandas as pd

nav = pd.read_excel("data/raw/02_nav_history.xlsx")
nav = nav.sort_values(["amfi_code","date"])
nav = nav.drop_duplicates()
nav["nav"] = nav.groupby("amfi_code")["nav"].ffill()
nav = nav[nav["nav"]>0]
nav.to_csv("data/preprossed/nav_history_clean.csv", index=False)
print("clean data saved")