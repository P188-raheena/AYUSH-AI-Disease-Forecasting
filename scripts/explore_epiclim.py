import pandas as pd

df = pd.read_csv("data/telangana_epiclim_processed.csv")

# 1. Disease-wise analysis
print("\n========== DISEASE-WISE CASES ==========")

disease_analysis = df.groupby("Disease").agg(
    Total_Cases=("Cases", "sum"),
    Average_Cases=("Cases", "mean"),
    Maximum_Cases=("Cases", "max"),
    Records=("Cases", "count")
).sort_values("Total_Cases", ascending=False)

print(disease_analysis)

# 2. District-wise analysis
print("\n========== DISTRICT-WISE CASES ==========")

district_analysis = df.groupby("district").agg(
    Total_Cases=("Cases", "sum"),
    Average_Cases=("Cases", "mean"),
    Records=("Cases", "count")
).sort_values("Total_Cases", ascending=False)

print(district_analysis)

# 3. Year-wise analysis
print("\n========== YEAR-WISE CASES ==========")

year_analysis = df.groupby("year")["Cases"].sum()

print(year_analysis)

# 4. Save analysis results
disease_analysis.to_csv("data/disease_analysis.csv")
district_analysis.to_csv("data/district_analysis.csv")
year_analysis.to_csv("data/year_analysis.csv")

print("\nAnalysis completed!")
print("Three analysis CSV files created successfully.")