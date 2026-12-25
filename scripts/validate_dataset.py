import pandas as pd

df = pd.read_csv("data/telangana_epiclim_processed.csv")

print("========== DATA QUALITY VALIDATION ==========")

# 1. Negative disease cases
print("\nNegative Cases:")
print(df[df["Cases"] < 0])

# 2. Negative rainfall
print("\nNegative Rainfall:")
print(df[df["preci"] < 0])

# 3. Invalid coordinates
print("\nInvalid Coordinates:")
print(df[
    ~df["Latitude"].between(-90, 90) |
    ~df["Longitude"].between(-180, 180)
])

# 4. Temperature outliers
print("\nTemperature below 0°C:")
print(df[df["Temp_C"] < 0])

print("\nTemperature above 50°C:")
print(df[df["Temp_C"] > 50])

# 5. Duplicate observations
print("\nExact duplicate rows:", df.duplicated().sum())

# 6. Missing values
print("\nMissing values:")
print(df.isnull().sum())

print("\n========== VALIDATION COMPLETED ==========")