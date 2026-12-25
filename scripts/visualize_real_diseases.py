import pandas as pd
import plotly.express as px
import os

os.makedirs("data/visualizations", exist_ok=True)

# Load analysis results
disease = pd.read_csv("data/real_disease_summary.csv")
yearly = pd.read_csv("data/real_yearly_disease_summary.csv")
district = pd.read_csv("data/real_district_disease_summary.csv")

# 1. Disease-wise comparison
fig1 = px.bar(
    disease,
    x="Disease",
    y="Total_Reported_Cases",
    color="Disease",
    title="Historical Disease-wise Reported Cases - Telangana",
    text="Total_Reported_Cases"
)

fig1.update_layout(
    xaxis_title="Disease",
    yaxis_title="Total Reported Cases",
    template="plotly_dark",
    showlegend=False
)

fig1.write_html("data/visualizations/real_disease_comparison.html")


# 2. Year-wise disease trends
fig2 = px.line(
    yearly,
    x="year",
    y="Total_Reported_Cases",
    color="Disease",
    markers=True,
    title="Year-wise Historical Disease Reports - Telangana"
)

fig2.update_layout(
    xaxis_title="Year",
    yaxis_title="Total Reported Cases",
    template="plotly_dark"
)

fig2.write_html("data/visualizations/real_yearly_trends.html")


# 3. District-wise disease distribution
fig3 = px.bar(
    district,
    x="district",
    y="Total_Reported_Cases",
    color="Disease",
    title="District-wise Disease Distribution - Telangana",
    barmode="group"
)

fig3.update_layout(
    xaxis_title="District",
    yaxis_title="Total Reported Cases",
    template="plotly_dark"
)

fig3.write_html("data/visualizations/real_district_distribution.html")


print("========== VISUALIZATION COMPLETED ==========")
print("1. Disease comparison chart created")
print("2. Yearly disease trend chart created")
print("3. District distribution chart created")
print("Files saved in data/visualizations/")