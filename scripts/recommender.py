import pandas as pd

perf = pd.read_csv(
    "../data/preprossed/scheme_performance_clean.csv"
)

def recommend_funds(risk_appetite):

    risk_map = {
        "Low": ["Low", "Low to Moderate"],
        "Moderate": ["Moderate"],
        "High": ["High", "Very High"]
    }

    if risk_appetite not in risk_map:
        print("\nPlease enter: Low / Moderate / High")
        return

    valid_grades = risk_map[risk_appetite]

    filtered = perf[
        perf["risk_grade"].isin(valid_grades)
    ]

    top3 = (
        filtered
        .sort_values(
            "sharpe_ratio",
            ascending=False
        )
        .head(3)
    )

    print(
        f"\nTop 3 Fund Recommendations for {risk_appetite} Risk Appetite\n"
    )

    print(
        top3[
            [
                "scheme_name",
                "fund_house",
                "risk_grade",
                "sharpe_ratio",
                "return_3yr_pct",
                "expense_ratio_pct"
            ]
        ].to_string(index=False)
    )

    return top3

if __name__ == "__main__":

    print("\nMutual Fund Recommender")
    print("-----------------------")

    user_input = input(
        "Enter Risk Appetite (Low/Moderate/High): "
    )

    recommend_funds(user_input)