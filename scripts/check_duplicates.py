import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

FILE_PATH = os.path.join(
    BASE_DIR,
    "data",
    "raw",
    "Final_data.csv"
)

df = pd.read_csv(FILE_PATH)

# Extract Telangana
df = df[
    df["state_ut"].str.strip().str.lower() == "telangana"
].copy()

# Construct date
df["date"] = pd.to_datetime(
    dict(
        year=df["year"],
        month=df["mon"],
        day=df["day"]
    )
)

# Identify repeated observations
duplicate_columns = [
    "state_ut",
    "district",
    "Disease",
    "date"
]

duplicates = df[
    df.duplicated(
        subset=duplicate_columns,
        keep=False
    )
].sort_values(duplicate_columns)

print("\n========== DUPLICATE INVESTIGATION ==========")

print("Total Telangana records:", len(df))

print("Repeated rows:", len(duplicates))

print("\nRepeated observations:")

if duplicates.empty:
    print("No duplicates found.")
else:
    print(
        duplicates[
            duplicate_columns
            + ["Cases", "Deaths", "preci", "Temp"]
        ].to_string(index=False)
    )

# Invalid case values
numeric_cases = pd.to_numeric(
    df["Cases"],
    errors="coerce"
)

invalid = df[numeric_cases.isna()]

print("\n========== INVALID CASE VALUES ==========")

print(invalid.to_string(index=False))

print("\n========== INVESTIGATION COMPLETED ==========")