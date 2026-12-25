
import pandas as pd
from modules.preprocessing import load_and_clean_data


def analyze_seasonal_weather():

    df = load_and_clean_data()

    # Assign seasons
    def get_season(month):

        if month in [12, 1, 2]:
            return "Winter"

        elif month in [3, 4, 5]:
            return "Summer"

        elif month in [6, 7, 8, 9]:
            return "Monsoon"

        else:
            return "Post-Monsoon"

    df["season"] = df["month"].apply(get_season)

    # Seasonal disease analysis
    seasonal_disease = (
        df.groupby(["season", "disease"])["cases"]
        .agg(["sum", "mean"])
        .reset_index()
    )

    seasonal_disease.columns = [
        "Season",
        "Disease",
        "Total Cases",
        "Average Cases"
    ]

    seasonal_disease["Average Cases"] = (
        seasonal_disease["Average Cases"].round(2)
    )

    # District-wise seasonal analysis
    district_season = (
        df.groupby(["district", "season"])["cases"]
        .sum()
        .reset_index()
    )

    district_season.columns = [
        "District",
        "Season",
        "Total Cases"
    ]

    # Weather analysis
    weather_summary = (
        df.groupby("season")
        .agg(
            Average_Rainfall=("rainfall", "mean"),
            Average_Temperature=("temperature", "mean"),
            Average_Cases=("cases", "mean")
        )
        .reset_index()
    )

    weather_summary = weather_summary.round(2)

    # Weather and disease correlation
    rainfall_correlation = df["rainfall"].corr(df["cases"])

    temperature_correlation = df["temperature"].corr(df["cases"])

    correlation = pd.DataFrame({
        "Weather Factor": [
            "Rainfall",
            "Temperature"
        ],
        "Correlation with Cases": [
            round(rainfall_correlation, 3),
            round(temperature_correlation, 3)
        ]
    })

    return (
        df,
        seasonal_disease,
        district_season,
        weather_summary,
        correlation
    )


if __name__ == "__main__":

    (
        df,
        seasonal,
        district,
        weather,
        correlation
    ) = analyze_seasonal_weather()

    print("\n========== SEASONAL DISEASE ANALYSIS ==========")
    print(seasonal.to_string(index=False))

    print("\n========== WEATHER ANALYSIS ==========")
    print(weather.to_string(index=False))

    print("\n========== WEATHER CORRELATION ==========")
    print(correlation.to_string(index=False))