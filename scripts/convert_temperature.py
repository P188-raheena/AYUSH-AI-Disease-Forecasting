import pandas as pd

# Load cleaned Telangana dataset
df = pd.read_csv("data/telangana_epiclim_cleaned.csv")

# Preserve original temperature
df["Temp_K"] = df["Temp"]

# Convert Kelvin to Celsius
df["Temp_C"] = df["Temp_K"] - 273.15

# Round Celsius values
df["Temp_C"] = df["Temp_C"].round(2)

# Save separately
df.to_csv(
    "data/telangana_epiclim_processed.csv",
    index=False
)

print("========== TEMPERATURE CONVERSION ==========")

print("\nOriginal temperature (Kelvin):")
print(df["Temp_K"].describe())

print("\nConverted temperature (Celsius):")
print(df["Temp_C"].describe())

print("\nSample records:")
print(df[["district", "Disease", "Temp_K", "Temp_C"]].head(10))

print("\nSaved: data/telangana_epiclim_processed.csv")