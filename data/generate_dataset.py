import pandas as pd
import numpy as np
import os

np.random.seed(42)

districts = {
    "Hyderabad": (17.3850, 78.4867),
    "Medchal": (17.6299, 78.4814),
    "Rangareddy": (17.2543, 78.0476)
}

diseases = [
    "Respiratory Infection",
    "Digestive Disorder",
    "Skin Disease"
]

records = []

dates = pd.date_range(
    start="2024-01-01",
    periods=24,
    freq="MS"
)

for district, coordinates in districts.items():

    latitude, longitude = coordinates

    for disease in diseases:

        base_cases = np.random.randint(30, 100)

        for date in dates:

            month = date.month

            # Seasonal variation
            seasonal_factor = 1.0

            if month in [6, 7, 8, 9]:
                seasonal_factor = 1.4

            elif month in [12, 1, 2]:
                seasonal_factor = 1.2

            # Gradual trend
            trend = (date.month + (date.year - 2024) * 12) * 0.5

            # Random variation
            noise = np.random.randint(-8, 9)

            cases = int(
                base_cases * seasonal_factor
                + trend
                + noise
            )

            cases = max(cases, 0)

            rainfall = np.random.uniform(10, 250)
            temperature = np.random.uniform(20, 40)

            records.append({
                "date": date,
                "district": district,
                "state": "Telangana",
                "disease": disease,
                "cases": cases,
                "latitude": latitude,
                "longitude": longitude,
                "rainfall": round(rainfall, 2),
                "temperature": round(temperature, 2)
            })

# Create DataFrame
df = pd.DataFrame(records)

# Save dataset
output_path = os.path.join(
    os.path.dirname(__file__),
    "ayush_data.csv"
)

df.to_csv(output_path, index=False)

print("===================================")
print("AYUSH DATASET GENERATED SUCCESSFULLY")
print("===================================")
print("Total Records:", len(df))
print("Districts:", df["district"].nunique())
print("Diseases:", df["disease"].nunique())
print("Date Range:", df["date"].min(), "to", df["date"].max())
print("Saved at:", output_path)

print("\nDataset Preview:")
print(df.head())