import pandas as pd

txn = pd.read_excel("data/raw/08_investor_transactions.xlsx")
txn["transaction_type"] = txn["transaction_type"].str.strip().str.title()

valid_types = ["Sip", "Lumpsum", "Redemption"]
txn = txn[txn["transaction_type"].isin(valid_types)]

txn = txn[txn["amount_inr"] > 0]

valid_kyc = ["Verified", "Pending"]
txn = txn[txn["kyc_status"].isin(valid_kyc)]

txn.to_csv("data/preprossed/investor_transactions_clean.csv", index=False)

print("Transactions cleaned successfully")