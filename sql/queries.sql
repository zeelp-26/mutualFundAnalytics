SELECT scheme_name, aum_crore
FROM fact_performance
ORDER BY aum_crore DESC
LIMIT 5;

SELECT AVG(nav) AS average_nav
FROM fact_nav;

SELECT amfi_code, AVG(nav)
FROM fact_nav
GROUP BY amfi_code;

SELECT amfi_code, expense_ratio_pct
FROM fact_performance
WHERE expense_ratio_pct < 1;

SELECT scheme_name, return_1yr_pct
FROM fact_performance
ORDER BY return_1yr_pct DESC
LIMIT 5;

SELECT state, COUNT(*)
FROM fact_transactions
GROUP BY state;

# total sip amount
SELECT SUM(amount_inr)
FROM fact_transactions
WHERE transaction_type='Sip';

#total redemption amount
SELECT SUM(amount_inr)
FROM fact_transactions
WHERE transaction_type='Redemption';

# kyc status count
SELECT kyc_status, COUNT(*)
FROM fact_transactions
GROUP BY kyc_status;

#risk grade count
SELECT risk_grade, COUNT(*)
FROM fact_performance
GROUP BY risk_grade;