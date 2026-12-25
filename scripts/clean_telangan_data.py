import pandas as pd

# Load original dataset
df = pd.read_csv("data/raw/Final_data.csv")

# Keep Telangana records
df = df[
    df["state_ut"].astype(str).str.strip().str.lower() == "telangana"
].copy()

# Preserve original district names
df["district_original"] = df["district"]

# Standardize district names
district_mapping = {
    "rangareddy": "Rangareddy",
    "mahbubnagar": "Mahabubnagar",
    "mahaboobnagar": "Mahabubnagar",
    "mahabubnagar": "Mahabubnagar",
    "rajanna sircilla": "Rajanna Sircilla"
}

df["district"] = (
    df["district"]
    .astype(str)
    .str.strip()
    .str.lower()
    .replace(district_mapping)
    .str.title()
)

# Convert cases to numeric
df["Cases"] = pd.to_numeric(df["Cases"], errors="coerce")

# Create date column
df["date"] = pd.to_datetime(
    dict(
        year=df["year"],
        month=df["mon"],
        day=df["day"]
    ),
    errors="coerce"
)

# Preserve missing values and all repeated observations
df.to_csv(
    "data/telangana_epiclim_cleaned.csv",
    index=False
)

print("========== CLEANING SUMMARY ==========")
print("Total Telangana records:", len(df))
print("Unique districts:", df["district"].nunique())
print("Unique diseases:", df["Disease"].nunique())
print("Missing case values:", df["Cases"].isna().sum())

print("\nDistrict names:")
print(sorted(df["district"].unique()))

print("\nSaved: data/telangana_epiclim_cleaned.csv")