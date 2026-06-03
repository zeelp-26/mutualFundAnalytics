import pandas as pd

# NAV History
nav = pd.read_excel("data/raw/02_nav_history.xlsx")
print("\n=== NAV HISTORY ===")
print(nav.columns)
print(nav.head())
print(nav.info())

# Scheme Performance
perf = pd.read_excel("data/raw/07_scheme_performance.xlsx")
print("\n=== SCHEME PERFORMANCE ===")
print(perf.columns)
print(perf.head())
print(perf.info())

# Investor Transactions
txn = pd.read_excel("data/raw/08_investor_transactions.xlsx")
print("\n=== INVESTOR TRANSACTIONS ===")
print(txn.columns)
print(txn.head())
print(txn.info())