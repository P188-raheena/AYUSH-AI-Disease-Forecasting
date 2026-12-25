import pandas as pd
import plotly.express as px

# Load processed real dataset
df = pd.read_csv("data/telangana_epiclim_processed.csv")

# Create output folder
import os
os.makedirs("data/visualizations", exist_ok=True)

# 1. Disease-wise cases
disease_data = df.groupby("Disease", as_index=False)["Cases"].sum()

fig1 = px.bar(
    disease_data,
    x="Disease",
    y="Cases",
    title="Total Reported Cases by Disease in Telangana",
    color="Disease"
)

fig1.write_html("data/visualizations/disease_cases.html")

# 2. District-wise cases
district_data = df.groupby("district", as_index=False)["Cases"].sum()
district_data = district_data.sort_values("Cases", ascending=False)

fig2 = px.bar(
    district_data,
    x="district",
    y="Cases",
    title="District-wise Reported Disease Cases",
    color="Cases"
)

fig2.write_html("data/visualizations/district_cases.html")

# 3. Year-wise cases
year_data = df.groupby("year", as_index=False)["Cases"].sum()

fig3 = px.line(
    year_data,
    x="year",
    y="Cases",
    markers=True,
    title="Year-wise Reported Disease Cases in Telangana"
)

fig3.write_html("data/visualizations/yearly_trend.html")

print("========== VISUALIZATION COMPLETED ==========")
print("1. Disease-wise chart created")
print("2. District-wise chart created")
print("3. Year-wise trend chart created")

print("\nFiles saved inside data/visualizations/")