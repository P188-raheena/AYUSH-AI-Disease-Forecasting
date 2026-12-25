import pandas as pd
import os

# Dataset path
BASE_DIR = os.path.dirname(os.path.dirname(__file__))

FILE_PATH = os.path.join(
    BASE_DIR,
    "data",
    "raw",
    "Final_data.csv"
)

# Load original dataset
df = pd.read_csv(FILE_PATH)

print("\n========== FULL DATASET INSPECTION ==========")

print("Total records:", len(df))
print("Total columns:", len(df.columns))

print("\nColumns:")
print(df.columns.tolist())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Convert cases temporarily for validation
cases_numeric = pd.to_numeric(
    df["Cases"],
    errors="coerce"
)

print("\nInvalid case values:", cases_numeric.isnull().sum())

# Create date for inspection
df["date"] = pd.to_datetime(
    dict(
        year=df["year"],
        month=df["mon"],
        day=df["day"]
    ),
    errors="coerce"
)

print("\nInvalid dates:", df["date"].isnull().sum())

# State distribution
print("\nTop 15 States:")
print(df["state_ut"].value_counts().head(15))

# Extract Telangana
telangana = df[
    df["state_ut"].astype(str).str.strip().str.lower()
    == "telangana"
].copy()

print("\n========== TELANGANA DATA ==========")

print("Total Telangana records:", len(telangana))

print("\nDistricts:")
print(telangana["district"].nunique())
print(telangana["district"].value_counts())

print("\nDiseases:")
print(telangana["Disease"].nunique())
print(telangana["Disease"].value_counts())

print("\nYear distribution:")
print(telangana["year"].value_counts().sort_index())

# Check duplicate observations
duplicate_columns = [
    "state_ut",
    "district",
    "Disease",
    "date"
]

print(
    "\nPotential duplicate observations:",
    telangana.duplicated(
        subset=duplicate_columns,
        keep=False
    ).sum()
)

print("\nTelangana data preview:")
print(telangana.head(10).to_string(index=False))

print("\n========== INSPECTION COMPLETED ==========")