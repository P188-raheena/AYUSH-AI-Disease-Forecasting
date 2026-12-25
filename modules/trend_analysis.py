import pandas as pd
from modules.preprocessing import load_and_clean_data


def analyze_disease_trends():

    df = load_and_clean_data()

    results = []

    # Analyze each district and disease
    for (district, disease), group in df.groupby(
        ["district", "disease"]
    ):

        group = group.sort_values("date")

        # Previous 3 months
        previous = group["cases"].iloc[-6:-3].mean()

        # Latest 3 months
        recent = group["cases"].iloc[-3:].mean()

        # Calculate growth percentage
        if previous > 0:
            growth = ((recent - previous) / previous) * 100
        else:
            growth = 0

        # Identify trend
        if growth > 10:
            trend = "Increasing"

        elif growth < -10:
            trend = "Decreasing"

        else:
            trend = "Stable"

        results.append({
            "District": district,
            "Disease": disease,
            "Previous Average": round(previous, 2),
            "Recent Average": round(recent, 2),
            "Growth Percentage": round(growth, 2),
            "Trend": trend
        })

    return pd.DataFrame(results)


if __name__ == "__main__":

    trends = analyze_disease_trends()

    print("\n========== DISEASE TREND ANALYSIS ==========")

    print(trends.to_string(index=False))

    print("\nTrend Summary:")

    print(trends["Trend"].value_counts())