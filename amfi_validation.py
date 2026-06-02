import pandas as pd

fund_master = pd.read_excel("data/raw/01_fund_master.xlsx")
nav_history = pd.read_excel("data/raw/02_nav_history.xlsx")

fund_codes = set(fund_master["amfi_code"])
nav_codes = set(nav_history["amfi_code"])

missing_codes = fund_codes - nav_codes

print("Fund Master Codes:", len(fund_codes))
print("NAV History Codes:", len(nav_codes))

print("Missing Codes:", len(missing_codes))

if len(missing_codes) == 0:
    print("All AMFI codes exist in nav_history")
else:
    print("Missing AMFI Codes:")
    print(missing_codes)