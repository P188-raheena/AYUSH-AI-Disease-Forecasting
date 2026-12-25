from modules.preprocessing import load_and_clean_data
from modules.trend_analysis import analyze_disease_trends
from modules.anomaly_detection import detect_anomalies
from modules.season_weather import analyze_seasonal_weather
from modules.ai_insights import generate_insights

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

print("\n========== AYUSH AI INSIGHTS ==========\n")
print(result.to_string(index=False))