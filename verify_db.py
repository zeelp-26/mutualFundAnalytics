import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("sqlite:///data/db/bluestock_mf.db")

nav_count = pd.read_sql("SELECT COUNT(*) as cnt FROM fact_nav", engine)
txn_count = pd.read_sql("SELECT COUNT(*) as cnt FROM fact_transactions", engine)
perf_count = pd.read_sql("SELECT COUNT(*) as cnt FROM fact_performance", engine)

print("NAV Rows:")
print(nav_count)

print("Transactions Rows:")
print(txn_count)

print("Performance Rows:")
print(perf_count)