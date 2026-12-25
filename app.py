import streamlit as st
import pandas as pd
import plotly.express as px
import io

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4

from modules.preprocessing import load_and_clean_data
from modules.trend_analysis import analyze_disease_trends
from modules.forecasting import forecast_disease
from modules.anomaly_detection import detect_anomalies
from modules.geo_map import create_disease_map
from modules.season_weather import analyze_seasonal_weather
from modules.ai_insights import generate_insights

from streamlit_folium import st_folium


# PAGE CONFIGURATION
st.set_page_config(
    page_title="AYUSH AI Disease Monitoring",
    page_icon="🏥",
    layout="wide"
)


# CUSTOM STYLE
st.markdown("""
<style>
.stApp {
    background-color: #0b1120;
    color: white;
}
[data-testid="stMetric"] {
    background-color: #172033;
    padding: 18px;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)


# LOAD DATA
df = load_and_clean_data()

trends = analyze_disease_trends()

anomalies = detect_anomalies()

(
    seasonal_df,
    seasonal_disease,
    district_season,
    weather_summary,
    weather_correlation
) = analyze_seasonal_weather()


# GENERATE AI-ASSISTED INSIGHTS
insights = generate_insights(
    df,
    trends,
    anomalies,
    seasonal_disease,
    weather_summary
)


# PDF REPORT GENERATOR
def generate_pdf_report():

    buffer = io.BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4
    )

    styles = getSampleStyleSheet()

    elements = []

    elements.append(
        Paragraph(
            "AI-Assisted AYUSH Disease Monitoring Report",
            styles["Title"]
        )
    )

    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph(
            "Demonstration report generated using synthetic data.",
            styles["Normal"]
        )
    )

    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph("1. Dataset Summary", styles["Heading2"])
    )

    summary = [
        ["Metric", "Value"],
        ["Total Records", str(len(df))],
        ["Total Districts", str(df["district"].nunique())],
        ["Total Diseases", str(df["disease"].nunique())],
        ["Total Cases", str(int(df["cases"].sum()))]
    ]

    table = Table(summary)

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 1, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 8)
    ]))

    elements.append(table)
    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph("2. Disease Trend Analysis", styles["Heading2"])
    )

    trend_data = [
        ["District", "Disease", "Growth %", "Trend"]
    ]

    for _, row in trends.iterrows():
        trend_data.append([
            str(row["District"]),
            str(row["Disease"]),
            str(row["Growth Percentage"]),
            str(row["Trend"])
        ])

    table = Table(trend_data, repeatRows=1)

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("PADDING", (0, 0), (-1, -1), 6)
    ]))

    elements.append(table)
    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph("3. Seasonal Disease Analysis", styles["Heading2"])
    )

    season_data = [
        ["Season", "Disease", "Total Cases", "Average Cases"]
    ]

    for _, row in seasonal_disease.iterrows():
        season_data.append([
            str(row["Season"]),
            str(row["Disease"]),
            str(row["Total Cases"]),
            str(row["Average Cases"])
        ])

    table = Table(season_data, repeatRows=1)

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("PADDING", (0, 0), (-1, -1), 6)
    ]))

    elements.append(table)
    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph("4. Weather Analysis", styles["Heading2"])
    )

    weather_data = [
        [
            "Season",
            "Avg Rainfall",
            "Avg Temperature",
            "Avg Cases"
        ]
    ]

    for _, row in weather_summary.iterrows():
        weather_data.append([
            str(row["season"]),
            str(row["Average_Rainfall"]),
            str(row["Average_Temperature"]),
            str(row["Average_Cases"])
        ])

    table = Table(weather_data, repeatRows=1)

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("PADDING", (0, 0), (-1, -1), 6)
    ]))

    elements.append(table)
    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph("5. Anomaly Detection", styles["Heading2"])
    )

    detected = anomalies[
        anomalies["status"] == "Anomaly Detected"
    ]

    elements.append(
        Paragraph(
            f"Total unusual patterns detected: {len(detected)}",
            styles["Normal"]
        )
    )

    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph("6. Weather Correlation", styles["Heading2"])
    )

    correlation_data = [
        ["Weather Factor", "Correlation"]
    ]

    for _, row in weather_correlation.iterrows():
        correlation_data.append([
            str(row["Weather Factor"]),
            str(row["Correlation with Cases"])
        ])

    table = Table(correlation_data)

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 8)
    ]))

    elements.append(table)
    elements.append(Spacer(1, 20))

    # AI INSIGHTS SECTION
    elements.append(
        Paragraph("7. AI-Assisted Insights", styles["Heading2"])
    )

    for _, row in insights.iterrows():

        elements.append(
            Paragraph(
                str(row["Category"]),
                styles["Heading3"]
            )
        )

        elements.append(
            Paragraph(
                str(row["Insight"]),
                styles["Normal"]
            )
        )

        elements.append(
            Paragraph(
                "Recommendation: " + str(row["Recommendation"]),
                styles["Normal"]
            )
        )

        elements.append(Spacer(1, 10))

    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph(
            "Disclaimer: This report uses synthetic demonstration "
            "data. The results are not verified medical findings, "
            "weather-based causal conclusions, or real-world "
            "public-health predictions.",
            styles["Italic"]
        )
    )

    document.build(elements)

    buffer.seek(0)

    return buffer.getvalue()


# SIDEBAR
st.sidebar.title("🏥 AYUSH AI")

st.sidebar.caption("Disease Trend & Risk Monitoring")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Disease Trends",
        "Disease Forecasting",
        "Anomaly Detection",
        "Geographical Risk Map",
        "Seasonal Analysis",
        "Weather Analysis",
        "AI Insights",
        "AI Reports",
        "Dataset"
    ]
)

st.sidebar.info(
    "Demonstration prototype using synthetic data. "
    "Results are not real-world health predictions."
)


# DASHBOARD
if page == "Dashboard":

    st.title("🏥 AI-Assisted AYUSH Disease Monitoring")

    st.write(
        "Disease Trend Detection and Public-Health Risk Forecasting"
    )

    st.warning(
        "This dashboard uses synthetic demonstration data."
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Records", len(df))
    col2.metric("Districts", df["district"].nunique())
    col3.metric("Diseases", df["disease"].nunique())
    col4.metric("Total Cases", int(df["cases"].sum()))

    st.divider()

    st.subheader("📊 Disease Distribution")

    disease_data = (
        df.groupby("disease")["cases"]
        .sum()
        .reset_index()
    )

    fig = px.pie(
        disease_data,
        names="disease",
        values="cases",
        hole=0.45,
        title="Cases by Disease"
    )

    st.plotly_chart(fig, width="stretch")

    st.subheader("📈 Monthly Disease Trends")

    monthly = (
        df.groupby("date")["cases"]
        .sum()
        .reset_index()
    )

    fig = px.line(
        monthly,
        x="date",
        y="cases",
        markers=True,
        title="Monthly Disease Cases"
    )

    st.plotly_chart(fig, width="stretch")

    st.subheader("📍 District-wise Case Distribution")

    district_data = (
        df.groupby("district")["cases"]
        .sum()
        .reset_index()
    )

    fig = px.bar(
        district_data,
        x="district",
        y="cases",
        color="district",
        title="Cases by District"
    )

    st.plotly_chart(fig, width="stretch")


# DISEASE TRENDS
elif page == "Disease Trends":

    st.title("📈 Disease Trend Analysis")

    st.dataframe(trends, width="stretch")

    fig = px.bar(
        trends,
        x="Disease",
        y="Growth Percentage",
        color="Trend",
        facet_col="District",
        title="Disease Growth by District"
    )

    st.plotly_chart(fig, width="stretch")


# FORECASTING
elif page == "Disease Forecasting":

    st.title("🔮 Disease Forecasting")

    district = st.selectbox(
        "Select District",
        sorted(df["district"].unique())
    )

    disease = st.selectbox(
        "Select Disease",
        sorted(df["disease"].unique())
    )

    if st.button("Generate Forecast"):

        forecast = forecast_disease(
            district,
            disease,
            periods=6
        )

        forecast_df = (
            forecast.rename("Predicted Cases")
            .reset_index()
        )

        forecast_df.columns = [
            "Date",
            "Predicted Cases"
        ]

        st.success("Forecast generated successfully!")

        st.dataframe(forecast_df, width="stretch")

        fig = px.line(
            forecast_df,
            x="Date",
            y="Predicted Cases",
            markers=True,
            title=f"Forecast: {disease} in {district}"
        )

        st.plotly_chart(fig, width="stretch")

        st.caption("Experimental forecast based on synthetic data.")


# ANOMALY DETECTION
elif page == "Anomaly Detection":

    st.title("🚨 Disease Anomaly Detection")

    detected = anomalies[
        anomalies["status"] == "Anomaly Detected"
    ]

    col1, col2 = st.columns(2)

    col1.metric("Total Records", len(anomalies))
    col2.metric("Detected Anomalies", len(detected))

    st.dataframe(
        detected[
            ["date", "district", "disease", "cases", "status"]
        ],
        width="stretch"
    )

    fig = px.scatter(
        anomalies,
        x="date",
        y="cases",
        color="status",
        hover_data=["district", "disease"],
        title="Normal vs Unusual Case Patterns"
    )

    st.plotly_chart(fig, width="stretch")


# GEOGRAPHICAL RISK MAP
elif page == "Geographical Risk Map":

    st.title("🗺️ Geographical Disease Risk Map")

    st.warning(
        "Demonstration risk levels calculated from synthetic data."
    )

    disease_map = create_disease_map(df)

    st_folium(
        disease_map,
        width=1100,
        height=550
    )

    map_summary = (
        df.groupby("district")["cases"]
        .sum()
        .reset_index()
    )

    st.subheader("District-wise Case Summary")

    st.dataframe(map_summary, width="stretch")


# SEASONAL ANALYSIS
elif page == "Seasonal Analysis":

    st.title("🌦️ Seasonal Disease Analysis")

    st.write(
        "Explore disease patterns across different seasons."
    )

    st.subheader("Seasonal Disease Cases")

    st.dataframe(
        seasonal_disease,
        width="stretch"
    )

    fig = px.bar(
        seasonal_disease,
        x="Season",
        y="Total Cases",
        color="Disease",
        barmode="group",
        title="Disease Cases Across Seasons"
    )

    st.plotly_chart(fig, width="stretch")

    st.subheader("District-wise Seasonal Cases")

    st.dataframe(
        district_season,
        width="stretch"
    )

    fig = px.bar(
        district_season,
        x="Season",
        y="Total Cases",
        color="District",
        barmode="group",
        title="Seasonal Cases by District"
    )

    st.plotly_chart(fig, width="stretch")


# WEATHER ANALYSIS
elif page == "Weather Analysis":

    st.title("🌧️ Weather Impact Analysis")

    st.write(
        "Explore rainfall, temperature and disease case patterns."
    )

    st.subheader("Weather Summary")

    st.dataframe(
        weather_summary,
        width="stretch"
    )

    col1, col2 = st.columns(2)

    with col1:

        fig = px.bar(
            weather_summary,
            x="season",
            y="Average_Rainfall",
            title="Average Rainfall by Season",
            labels={
                "season": "Season",
                "Average_Rainfall": "Rainfall"
            }
        )

        st.plotly_chart(fig, width="stretch")

    with col2:

        fig = px.bar(
            weather_summary,
            x="season",
            y="Average_Temperature",
            title="Average Temperature by Season",
            labels={
                "season": "Season",
                "Average_Temperature": "Temperature"
            }
        )

        st.plotly_chart(fig, width="stretch")

    st.subheader("🌡️ Weather vs Disease Cases")

    fig = px.scatter(
        df,
        x="rainfall",
        y="cases",
        color="disease",
        hover_data=["district", "date"],
        title="Rainfall vs Disease Cases"
    )

    st.plotly_chart(fig, width="stretch")

    fig = px.scatter(
        df,
        x="temperature",
        y="cases",
        color="disease",
        hover_data=["district", "date"],
        title="Temperature vs Disease Cases"
    )

    st.plotly_chart(fig, width="stretch")

    st.subheader("Weather Correlation Results")

    st.dataframe(
        weather_correlation,
        width="stretch"
    )

    st.info(
        "Correlation describes statistical association only. "
        "It does not establish that weather causes disease."
    )


# AI INSIGHTS
elif page == "AI Insights":

    st.title("🧠 AI-Assisted Disease Insights")

    st.write(
        "Automated analysis of disease patterns, regional cases, "
        "seasonality, unusual records and weather correlations."
    )

    st.warning(
        "These insights are generated using rule-based analysis "
        "of synthetic demonstration data. They are not medical "
        "advice or real-world public-health alerts."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Insight Categories",
        len(insights)
    )

    col2.metric(
        "Detected Anomalies",
        int((anomalies["status"] == "Anomaly Detected").sum())
    )

    col3.metric(
        "District-Disease Groups",
        len(trends)
    )

    st.divider()

    for index, row in insights.iterrows():

        with st.container(border=True):

            st.subheader(
                "🔎 " + str(row["Category"])
            )

            st.write(
                str(row["Insight"])
            )

            st.info(
                "💡 Recommendation: " +
                str(row["Recommendation"])
            )

    st.divider()

    st.subheader("📊 Insights Summary")

    st.dataframe(
        insights,
        width="stretch",
        hide_index=True
    )

    csv_data = insights.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        "⬇️ Download AI Insights CSV",
        data=csv_data,
        file_name="AYUSH_AI_Insights.csv",
        mime="text/csv"
    )


# AI REPORTS
elif page == "AI Reports":

    st.title("📄 Automated Disease Analysis Reports")

    st.write(
        "Generate a downloadable PDF containing disease trends, "
        "seasonal analysis, weather analysis, anomaly summaries "
        "and AI-assisted insights."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Cases", int(df["cases"].sum()))

    col2.metric(
        "Seasonal Categories",
        seasonal_disease["Season"].nunique()
    )

    col3.metric(
        "Anomalies",
        int((anomalies["status"] == "Anomaly Detected").sum())
    )

    st.subheader("Report Preview")

    st.write("Disease Trends")
    st.dataframe(trends, width="stretch")

    st.write("Seasonal Analysis")
    st.dataframe(seasonal_disease, width="stretch")

    st.write("Weather Analysis")
    st.dataframe(weather_summary, width="stretch")

    st.write("AI-Assisted Insights")
    st.dataframe(insights, width="stretch")

    if st.button("Generate PDF Report"):

        pdf = generate_pdf_report()

        st.download_button(
            "⬇️ Download AYUSH AI Report",
            data=pdf,
            file_name="AYUSH_AI_Analysis_Report.pdf",
            mime="application/pdf"
        )


# DATASET
elif page == "Dataset":

    st.title("📁 AYUSH Disease Dataset")

    selected_district = st.selectbox(
        "Filter by District",
        ["All"] + sorted(df["district"].unique())
    )

    if selected_district != "All":

        display_df = df[
            df["district"] == selected_district
        ]

    else:

        display_df = df

    st.dataframe(
        display_df,
        width="stretch"
    )

    csv_data = display_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        "Download Dataset CSV",
        data=csv_data,
        file_name="ayush_disease_data.csv",
        mime="text/csv"
    )