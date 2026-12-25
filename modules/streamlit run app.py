
import pandas as pd


def generate_insights(
    df,
    trends,
    anomalies,
    seasonal_disease,
    weather_summary
):

    insights = []

    # 1. Highest reported disease
    disease_cases = (
        df.groupby("disease")["cases"]
        .sum()
        .sort_values(ascending=False)
    )

    highest_disease = disease_cases.index[0]
    highest_cases = int(disease_cases.iloc[0])

    insights.append({
        "Category": "Disease Analysis",
        "Insight": (
            f"{highest_disease} has the highest reported "
            f"case total ({highest_cases})."
        ),
        "Recommendation": (
            "Review disease-specific healthcare resources "
            "and monitor subsequent reports."
        )
    })

    # 2. Highest case district
    district_cases = (
        df.groupby("district")["cases"]
        .sum()
        .sort_values(ascending=False)
    )

    highest_district = district_cases.index[0]
    district_total = int(district_cases.iloc[0])

    insights.append({
        "Category": "Regional Analysis",
        "Insight": (
            f"{highest_district} has the highest recorded "
            f"case total ({district_total})."
        ),
        "Recommendation": (
            "Prioritize data review and healthcare resource "
            "planning for this district."
        )
    })

    # 3. Seasonal analysis
    season_cases = (
        seasonal_disease.groupby("Season")["Total Cases"]
        .sum()
        .sort_values(ascending=False)
    )

    highest_season = season_cases.index[0]

    insights.append({
        "Category": "Seasonal Analysis",
        "Insight": (
            f"{highest_season} has the highest total "
            f"disease cases in the dataset."
        ),
        "Recommendation": (
            "Review seasonal service requirements and "
            "prepare appropriate healthcare resources."
        )
    })

    # 4. Anomaly detection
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
            "Verify unusual records before taking "
            "public-health action."
        )
    })

    # 5. Weather analysis
    rainfall_corr = df["rainfall"].corr(df["cases"])
    temperature_corr = df["temperature"].corr(df["cases"])

    insights.append({
        "Category": "Weather Analysis",
        "Insight": (
            f"Rainfall correlation: {rainfall_corr:.3f}; "
            f"temperature correlation: {temperature_corr:.3f}."
        ),
        "Recommendation": (
            "Collect more reliable observations before "
            "drawing conclusions about weather and disease."
        )
    })

    # 6. Disease trend analysis
    increasing = trends[
        trends["Trend"] == "Increasing"
    ]

    decreasing = trends[
        trends["Trend"] == "Decreasing"
    ]

    stable = trends[
        trends["Trend"] == "Stable"
    ]

    insights.append({
        "Category": "Trend Analysis",
        "Insight": (
            f"Increasing: {len(increasing)}, "
            f"Decreasing: {len(decreasing)}, "
            f"Stable: {len(stable)} district-disease groups."
        ),
        "Recommendation": (
            "Continue monitoring trends and validate "
            "changes against additional real-world data."
        )
    })

    return pd.DataFrame(insights)