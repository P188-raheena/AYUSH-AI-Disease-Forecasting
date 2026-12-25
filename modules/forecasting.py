import pandas as pd
from statsmodels.tsa.holtwinters import ExponentialSmoothing

from modules.preprocessing import load_and_clean_data


def forecast_disease(district, disease, periods=6):

    df = load_and_clean_data()

    # Filter selected disease and district
    data = df[
        (df["district"] == district) &
        (df["disease"] == disease)
    ].copy()

    data = data.sort_values("date")

    # Create time series
    series = data.set_index("date")["cases"]

    series = series.asfreq("MS")

    # Train forecasting model
    model = ExponentialSmoothing(
        series,
        trend="add",
        seasonal=None,
        initialization_method="estimated"
    )

    fitted_model = model.fit()

    # Forecast future cases
    forecast = fitted_model.forecast(periods)

    forecast = forecast.clip(lower=0).round().astype(int)

    return forecast


if __name__ == "__main__":

    district = "Hyderabad"
    disease = "Respiratory Infection"

    result = forecast_disease(
        district,
        disease,
        periods=6
    )

    print("\n========== DISEASE FORECASTING ==========")

    print("District:", district)
    print("Disease:", disease)

    print("\nNext 6 Months Prediction:")

    print(result)