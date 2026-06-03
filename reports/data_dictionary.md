# Data Dictionary

## fact_nav

| Column    | Data Type | Description                          |
| --------- | --------- | ------------------------------------ |
| amfi_code | INTEGER   | Unique mutual fund scheme identifier |
| date      | DATE      | NAV date                             |
| nav       | REAL      | Net Asset Value of fund              |

## fact_transactions

| Column           | Data Type | Description                 |
| ---------------- | --------- | --------------------------- |
| investor_id      | TEXT      | Unique investor identifier  |
| transaction_date | DATE      | Date of transaction         |
| amfi_code        | INTEGER   | Mutual fund scheme code     |
| transaction_type | TEXT      | SIP, Lumpsum, or Redemption |
| amount_inr       | REAL      | Transaction amount in INR   |
| state            | TEXT      | Investor state              |
| kyc_status       | TEXT      | Verified or Pending         |

## fact_performance

| Column            | Data Type | Description                      |
| ----------------- | --------- | -------------------------------- |
| amfi_code         | INTEGER   | Mutual fund scheme code          |
| return_1yr_pct    | REAL      | 1-year return percentage         |
| return_3yr_pct    | REAL      | 3-year return percentage         |
| return_5yr_pct    | REAL      | 5-year return percentage         |
| expense_ratio_pct | REAL      | Expense ratio percentage         |
| aum_crore         | REAL      | Assets Under Management in crore |
