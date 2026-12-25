import pandas as pd


def generate_insights(df, trends, anomalies, seasonal_disease, weather_summary):

    insights = []

    # 1. Disease Analysis
    disease_cases = (
        df.groupby("disease")["cases"]
        .sum()
        .sort_values(ascending=False)
    )

    insights.append({
        "Category": "Disease Analysis",
        "Insight": (
            f"{disease_cases.index[0]} has the highest reported "
            f"case total ({int(disease_cases.iloc[0])})."
        ),
        "Recommendation": (
            "Review disease-specific healthcare resources and "
            "monitor subsequent reports."
        )
    })

    # 2. Regional Analysis
    district_cases = (
        df.groupby("district")["cases"]
        .sum()
        .sort_values(ascending=False)
    )

    insights.append({
        "Category": "Regional Analysis",
        "Insight": (
            f"{district_cases.index[0]} has the highest recorded "
            f"case total ({int(district_cases.iloc[0])})."
        ),
        "Recommendation": (
            "Prioritize data review and healthcare resource "
            "planning for this district."
        )
    })

    # 3. Seasonal Analysis
    season_cases = (
        seasonal_disease.groupby("Season")["Total Cases"]
        .sum()
        .sort_values(ascending=False)
    )

    insights.append({
        "Category": "Seasonal Analysis",
        "Insight": (
            f"{season_cases.index[0]} has the highest total "
            "disease cases in the dataset."
        ),
        "Recommendation": (
            "Review seasonal service requirements and prepare "
            "appropriate healthcare resources."
        )
    })

    # 4. Anomaly Detection
    detected = anomalies[
        anomalies["status"] == "Anomaly Detected"
    ]

    insights.append({
        "Category": "Anomaly Detection",
        "Insight": (
            f"{len(detected)} unusual records were flagged "
            "by the anomaly detection model."
        ),
        "Recommendation": (
            "Verify unusual records before taking public-health action."
        )
    })

    # 5. Weather Analysis
    rainfall_corr = df["rainfall"].corr(df["cases"])
    temperature_corr = df["temperature"].corr(df["cases"])

    insights.append({
        "Category": "Weather Analysis",
        "Insight": (
            f"Rainfall correlation: {rainfall_corr:.3f}; "
            f"temperature correlation: {temperature_corr:.3f}."
        ),
        "Recommendation": (
            "Collect more reliable observations before drawing "
            "conclusions about weather and disease."
        )
    })

    # 6. Trend Analysis
    increasing = len(trends[trends["Trend"] == "Increasing"])
    decreasing = len(trends[trends["Trend"] == "Decreasing"])
    stable = len(trends[trends["Trend"] == "Stable"])

    insights.append({
        "Category": "Trend Analysis",
        "Insight": (
            f"Increasing: {increasing}, "
            f"Decreasing: {decreasing}, "
            f"Stable: {stable} district-disease groups."
        ),
        "Recommendation": (
            "Continue monitoring trends and validate changes "
            "against additional real-world data."
        )
    })

    return pd.DataFrame(insights)