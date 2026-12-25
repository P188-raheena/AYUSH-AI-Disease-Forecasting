import pandas as pd

from modules.preprocessing import load_and_clean_data
from modules.trend_analysis import analyze_disease_trends
from modules.anomaly_detection import detect_anomalies
from modules.season_weather import analyze_seasonal_weather
from modules.ai_insights import generate_insights


def test_dataset_loading():
    df = load_and_clean_data()

    assert isinstance(df, pd.DataFrame)
    assert not df.empty


def test_disease_trends():
    trends = analyze_disease_trends()

    assert trends is not None


def test_anomaly_detection():
    anomalies = detect_anomalies()

    assert anomalies is not None


def test_seasonal_analysis():
    result = analyze_seasonal_weather()

    assert result is not None
    assert len(result) == 5


def test_ai_insights():
    df = load_and_clean_data()
    trends = analyze_disease_trends()
    anomalies = detect_anomalies()

    (
        seasonal_df,
        seasonal_disease,
        district_season,
        weather_summary,
        correlation
    ) = analyze_seasonal_weather()

    result = generate_insights(
        df,
        trends,
        anomalies,
        seasonal_disease,
        weather_summary
    )

    assert result is not None