import pandas as pd

df = pd.read_csv("data/telangana_epiclim_cleaned.csv")

print("========== MISSING VALUE ANALYSIS ==========")

missing = pd.DataFrame({
    "Missing Count": df.isnull().sum(),
    "Missing Percentage": (df.isnull().mean() * 100).round(2)
})

print(missing)

print("\n========== DATA TYPES ==========")
print(df.dtypes)

print("\n========== DATASET SUMMARY ==========")
print(df.describe(include="all").T)

print("\nAnalysis completed!")