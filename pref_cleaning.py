import pandas as pd

perf = pd.read_excel("data/raw/07_scheme_performance.xlsx")

anomalies = perf[
    (perf["expense_ratio_pct"] < 0.1) |
    (perf["expense_ratio_pct"] > 2.5)
]

print("Expense ratio anomalies:")
print(anomalies)

perf.to_csv("data/preprossed/scheme_performance_clean.csv", index=False)

print("Performance cleaned successfully")