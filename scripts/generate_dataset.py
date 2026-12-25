import pandas as pd
import numpy as np
import os

# Reproducible synthetic dataset
np.random.seed(42)

# District information
districts = {
    "Hyderabad": {
        "latitude": 17.3850,
        "longitude": 78.4867,
        "population_factor": 1.25
    },
    "Medchal": {
        "latitude": 17.6299,
        "longitude": 78.4814,
        "population_factor": 0.85
    },
    "Rangareddy": {
        "latitude": 17.2543,
        "longitude": 78.0476,
        "population_factor": 1.0
    }
}

# Disease categories
diseases = {
    "Respiratory Infection": {
        "base_cases": 85,
        "winter_factor": 1.35,
        "monsoon_factor": 1.20
    },
    "Digestive Disorder": {
        "base_cases": 75,
        "winter_factor": 1.05,
        "monsoon_factor": 1.40
    },
    "Skin Disease": {
        "base_cases": 65,
        "winter_factor": 0.95,
        "monsoon_factor": 1.30
    }
}

# Generate monthly dates
dates = pd.date_range(
    start="2024-01-01",
    end="2025-12-01",
    freq="MS"
)

records = []

for district, district_info in districts.items():

    latitude = district_info["latitude"]
    longitude = district_info["longitude"]

    population_factor = district_info["population_factor"]

    for disease, disease_info in diseases.items():

        base_cases = disease_info["base_cases"]

        for index, date in enumerate(dates):

            month = date.month

            # Seasonal classification
            if month in [12, 1, 2]:
                season = "Winter"
                seasonal_factor = disease_info["winter_factor"]

            elif month in [3, 4, 5]:
                season = "Summer"
                seasonal_factor = 0.95

            elif month in [6, 7, 8, 9]:
                season = "Monsoon"
                seasonal_factor = disease_info["monsoon_factor"]

            else:
                season = "Post-Monsoon"
                seasonal_factor = 1.10

            # Seasonal weather simulation
            rainfall_patterns = {
                "Winter": (15, 45),
                "Summer": (5, 30),
                "Monsoon": (120, 250),
                "Post-Monsoon": (40, 100)
            }

            rainfall_min, rainfall_max = rainfall_patterns[season]

            rainfall = np.random.uniform(
                rainfall_min,
                rainfall_max
            )

            temperature_patterns = {
                "Winter": (20, 30),
                "Summer": (30, 40),
                "Monsoon": (24, 33),
                "Post-Monsoon": (23, 32)
            }

            temp_min, temp_max = temperature_patterns[season]

            temperature = np.random.uniform(
                temp_min,
                temp_max
            )

            # Gradual long-term trend
            trend_factor = 1 + (index * 0.006)

            # Random variation
            noise = np.random.normal(0, 6)

            # Calculate synthetic cases
            cases = (
                base_cases
                * population_factor
                * seasonal_factor
                * trend_factor
                + noise
            )

            cases = max(0, int(round(cases)))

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

# Data validation
assert not df.empty, "Dataset is empty"

assert df.isnull().sum().sum() == 0, "Missing values found"

assert not df.duplicated(
    subset=["date", "district", "disease"]
).any(), "Duplicate records found"

assert (df["cases"] >= 0).all(), "Negative cases found"

assert df["latitude"].between(-90, 90).all()

assert df["longitude"].between(-180, 180).all()

assert df["rainfall"].ge(0).all()

assert df["temperature"].between(-10, 60).all()


# Save dataset
output_path = os.path.join(
    os.path.dirname(os.path.dirname(__file__)),
    "data",
    "ayush_data.csv"
)

df.to_csv(output_path, index=False)


# Display report
print("\n====================================")
print("AYUSH-AI DATASET GENERATED")
print("====================================")

print("Dataset type: SYNTHETIC DEMONSTRATION DATA")

print("Total records:", len(df))

print("Districts:", df["district"].nunique())

print("Diseases:", df["disease"].nunique())

print(
    "Date range:",
    df["date"].min(),
    "to",
    df["date"].max()
)

print("Missing values:", df.isnull().sum().sum())

print(
    "Duplicate records:",
    df.duplicated(
        subset=["date", "district", "disease"]
    ).sum()
)

print("Total synthetic cases:", df["cases"].sum())

print("\nDistrict distribution:")
print(df["district"].value_counts())

print("\nDisease distribution:")
print(df["disease"].value_counts())

print("\nDataset preview:")
print(df.head())

print("\nSaved successfully at:")
print(output_path)