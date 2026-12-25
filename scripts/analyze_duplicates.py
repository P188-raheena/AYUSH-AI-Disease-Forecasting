import pandas as pd

# Load original dataset
df = pd.read_csv("data/raw/Final_data.csv")

# Filter Telangana
tg = df[df["state_ut"].str.strip().str.lower() == "telangana"].copy()

# Create date column
tg["date"] = pd.to_datetime(
    dict(
        year=tg["year"],
        month=tg["mon"],
        day=tg["day"]
    ),
    errors="coerce"
)

# Identify repeated observations
key_columns = ["state_ut", "district", "Disease", "date"]

tg["is_exact_duplicate"] = tg.duplicated(keep=False)
tg["is_repeated_observation"] = tg.duplicated(
    subset=key_columns,
    keep=False
)

# Display summary
print("\n========== DUPLICATE SUMMARY ==========")
print("Telangana records:", len(tg))
print("Exact duplicate rows:", tg.duplicated(keep="first").sum())
print("Repeated observation rows:", tg["is_repeated_observation"].sum())

# Show all repeated observations
duplicates = tg[tg["is_repeated_observation"]].sort_values(key_columns)

print("\n========== REPEATED OBSERVATIONS ==========")
print(duplicates.to_string(index=False))

# Save investigation results separately
duplicates.to_csv(
    "data/duplicate_investigation.csv",
    index=False
)

print("\nSaved: data/duplicate_investigation.csv")