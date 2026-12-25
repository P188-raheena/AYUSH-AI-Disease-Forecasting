# AI-Assisted AYUSH Disease Trend Detection and Public Health Risk Forecasting

An intelligent disease monitoring, trend analysis, and public-health risk forecasting dashboard built using Python, Machine Learning, Statistical Analysis, and Streamlit.

## 🚀 Live Demo

**[Launch AYUSH-AI Application](https://ayush-ai-disease-forecasting-aubdpctqsefvulbcv7h8ge.streamlit.app/)**

### Key Features

- Disease Trend Analysis
- Machine Learning Risk Classification
- Six-Month Disease Forecasting
- Anomaly Detection
- Geographical Risk Visualization
- Seasonal Disease Analysis
- Weather Correlation Analysis
- Automated AI-Assisted Insights
- PDF Analytical Reports
- Historical Disease Dataset Analysis

> **Disclaimer:** This academic project uses both synthetic demonstration data and a separate historical EpiClim dataset. It is not a real-time disease surveillance system. Its analytical outputs are experimental and are not validated medical predictions or public-health alerts.

---

## 1. Project Overview

The **AI-Assisted AYUSH Disease Trend Detection and Public Health Risk Forecasting System** is a data analytics and machine learning application designed to demonstrate how disease records can be analyzed to identify trends, detect unusual patterns, forecast future cases, and explore geographical and seasonal variations.

The application combines:

- Data preprocessing and validation
- Machine learning algorithms
- Statistical forecasting
- Anomaly detection
- Geographical visualization
- Seasonal and weather analysis
- Automated analytical insights
- PDF report generation

The system provides an interactive dashboard developed using Streamlit.

It demonstrates how data-driven techniques can support disease surveillance research and public-health monitoring workflows.

## 2. Problem Statement

Analyzing disease patterns across geographical regions and different seasons requires processing large amounts of historical data.

Manual analysis can make it difficult to:

- Identify changing disease trends.
- Detect unusual increases or decreases in reported cases.
- Understand geographical variations.
- Explore seasonal disease patterns.
- Estimate future case patterns.
- Identify unusual observations.
- Present analytical findings effectively.

This project addresses these challenges through an integrated dashboard that demonstrates machine learning and statistical techniques for disease data analysis.

## 3. Project Objectives

1. Analyze historical disease patterns.
2. Identify increasing, decreasing, and stable disease trends.
3. Forecast disease case patterns for future months.
4. Classify demonstration risk categories using machine learning.
5. Detect unusual observations using anomaly detection.
6. Visualize geographical disease distribution.
7. Analyze seasonal variations.
8. Explore relationships between weather and disease cases.
9. Generate automated analytical insights.
10. Export analytical findings as PDF reports.

## 4. Key Features

### 4.1 Interactive Dashboard
- Overall disease case statistics.
- District-wise and disease-wise summaries.
- Interactive charts.
- Analytical indicators.

### 4.2 Disease Trend Analysis
- Historical disease pattern analysis.
- Month-wise comparisons.
- Growth percentage calculations.
- Increasing, decreasing, and stable trend classification.

### 4.3 Disease Forecasting
- Time-series forecasting using Exponential Smoothing.
- Six-month forecasting.
- Forecast visualization.

### 4.4 Machine Learning Risk Prediction
- Random Forest classification.
- Demonstration risk categorization.
- Risk distribution visualization.

### 4.5 Anomaly Detection
- Isolation Forest algorithm.
- Identification of unusual observations.
- Normal versus anomalous record classification.

### 4.6 Geographical Risk Visualization
- Interactive Folium map.
- District-level case distribution.
- Geographical visualization of demonstration risk categories.

### 4.7 Seasonal Disease Analysis
Analysis across four seasons:

- Winter
- Summer
- Monsoon
- Post-Monsoon

### 4.8 Weather Analysis
- Rainfall analysis.
- Temperature analysis.
- Pearson correlation analysis.
- Weather and disease data visualization.

### 4.9 Automated AI-Assisted Insights
- Disease-level observations.
- District-level analytical summaries.
- Seasonal pattern observations.
- Weather correlation insights.
- Anomaly summaries.

**Implementation note:** The current insights module uses rule-based automated analysis, not a generative AI model.

### 4.10 Report Generation
- Downloadable PDF analytical reports.
- CSV export functionality.
- Structured presentation of analytical findings.

---

## 5. Dataset Description

This project maintains two separate datasets for different analytical purposes.

### 5.1 Synthetic Demonstration Dataset

The synthetic dataset is generated using a Python script for demonstrating the dashboard's analytical and machine learning functionality.

| Attribute | Details |
|---|---|
| Total Records | 216 |
| Districts | 3 |
| Disease Categories | 3 |
| Time Period | January 2024 – December 2025 |
| Total Synthetic Cases | 20,380 |
| Missing Values | 0 |
| Data Type | Synthetic |

**Districts:**
- Hyderabad
- Medchal
- Rangareddy

**Disease Categories:**
- Respiratory Infection
- Digestive Disorder
- Skin Disease

**Dataset Features:**

| Feature | Description |
|---|---|
| Date | Monthly observation date |
| District | District name |
| State | State name |
| Disease | Disease category |
| Cases | Synthetic case count |
| Latitude | Geographical latitude |
| Longitude | Geographical longitude |
| Rainfall | Synthetic rainfall measurement |
| Temperature | Synthetic temperature measurement |

These records are synthetic and do not represent actual reported disease cases.

### 5.2 Historical EpiClim Dataset

The project also incorporates a historical disease and climate dataset from the EpiClim research dataset.

**Dataset Source:**  
https://zenodo.org/records/14580510

The original dataset contains 8,985 records. The Telangana subset was extracted and processed for regional analysis.

| Attribute | Details |
|---|---|
| Original Dataset Records | 8,985 |
| Telangana Subset Records | 218 |
| Districts | 19 |
| Disease Categories | 7 |
| Historical Period | 2009–2022 |
| Geographic Coverage | Telangana |
| Data Format | CSV |

**Disease Categories include:**
- Acute Diarrhoeal Disease
- Dengue
- Chikungunya
- Cholera
- Dengue and Chikungunya
- Acute Gastroenteritis
- Malaria

**Dataset Features:**

| Feature | Description |
|---|---|
| Date | Historical observation date |
| District | District name |
| Disease | Reported disease category |
| Cases | Reported case count |
| Deaths | Reported deaths, where available |
| Latitude | Geographical latitude |
| Longitude | Geographical longitude |
| Rainfall | Precipitation measurement |
| Temperature | Temperature measurement |
| LAI | Leaf Area Index |

### Historical Dataset Limitations

- The dataset contains historical reported records, not live surveillance information.
- The Telangana subset contains 218 records.
- Death information is missing for many observations and is preserved as missing rather than treated as zero.
- The records are not population-adjusted incidence rates.
- The dataset is not exclusively an AYUSH disease dataset.
- The historical observations are sparse in some later years.
- Results should not be interpreted as current disease prevalence or validated future forecasts.

**Important:** The synthetic demonstration dataset and historical EpiClim dataset are maintained separately. Their observations are not merged or presented as one dataset.

---

## 6. Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Web Framework | Streamlit |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Classification | Random Forest |
| Anomaly Detection | Isolation Forest |
| Time-Series Forecasting | Statsmodels |
| Data Visualization | Plotly |
| Geographical Visualization | Folium |
| Map Integration | Streamlit-Folium |
| Statistical Analysis | Pearson Correlation |
| PDF Generation | ReportLab |
| Automated Testing | Pytest |
| Dataset Format | CSV |

---

## 7. System Architecture

```text
             DATA SOURCES
                   |
          +--------+--------+
          |                 |
          v                 v
    Synthetic Data     Historical EpiClim
          |                 |
          v                 v
    Data Processing   Data Processing
          |                 |
          +--------+--------+
                   |
          Analytical Modules
                   |
    +--------------+--------------+
    |              |              |
    v              v              v
 Trend Analysis Forecasting  Risk Prediction
    |              |              |
    +--------------+--------------+
                   |
       +-----------+-----------+
       |           |           |
       v           v           v
   Anomaly     Seasonal     Weather
  Detection    Analysis    Analysis
       |           |           |
       +-----------+-----------+
                   |
          Automated Insights
                   |
          Streamlit Dashboard
                   |
          +--------+--------+
          |                 |
          v                 v
      PDF Reports       CSV Exports
```

---

## 8. Machine Learning and Analytical Methods

| Method | Application |
|---|---|
| Random Forest Classifier | Demonstration risk classification |
| Isolation Forest | Unusual observation detection |
| Exponential Smoothing | Time-series forecasting |
| Statistical Trend Analysis | Disease trend identification |
| Pearson Correlation | Weather relationship analysis |
| Rule-Based Analysis | Automated insights generation |

---

## 9. Project Structure

```text
AYUSH-AI/
│
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── data/
│   ├── raw/
│   │   └── Final_data.csv
│   │
│   ├── processed/
│   │
│   ├── visualizations/
│   │
│   ├── ayush_data.csv
│   ├── telangana_epiclim_cleaned.csv
│   ├── telangana_epiclim_processed.csv
│   ├── real_disease_summary.csv
│   ├── real_district_disease_summary.csv
│   ├── real_yearly_disease_summary.csv
│   ├── disease_analysis.csv
│   ├── district_analysis.csv
│   ├── year_analysis.csv
│   └── duplicate_investigation.csv
│
├── modules/
│   ├── preprocessing.py
│   ├── trend_analysis.py
│   ├── forecasting.py
│   ├── risk_prediction.py
│   ├── anomaly_detection.py
│   ├── geo_map.py
│   ├── season_weather.py
│   ├── ai_insights.py
│   └── real_disease_analysis.py
│
├── scripts/
│   ├── generate_dataset.py
│   ├── analyze_duplicates.py
│   ├── analyze_missing.py
│   ├── check_duplicates.py
│   ├── clean_telangan_data.py
│   ├── convert_temperature.py
│   ├── explore_epiclim.py
│   ├── inspect_real_dataset.py
│   ├── validate_dataset.py
│   ├── visualize_epiclim.py
│   └── visualize_real_diseases.py
│
├── tests/
│   └── test_insights.py
│
├── database/
├── models/
├── reports/
├── screenshots/
└── requirements.txt
```

---

## 10. Installation and Execution

### Prerequisites

- Python 3.10 or later.
- Git.
- Visual Studio Code or another Python IDE.

### Step 1: Clone the Repository

```bash
git clone https://github.com/P188-raheena/AYUSH-AI-Disease-Forecasting.git
```

### Step 2: Navigate to the Project

```bash
cd AYUSH-AI-Disease-Forecasting
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Environment

**Windows:**

```cmd
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the Application

```bash
streamlit run app.py
```

Open the application:

```text
http://localhost:8501
```

---

## 11. Automated Testing

The project includes automated tests using Pytest.

Run the test suite:

```bash
python -m pytest tests -v
```

The current test suite covers:

1. Dataset loading.
2. Disease trend analysis.
3. Anomaly detection.
4. Seasonal analysis.
5. AI-assisted insights.

**Latest test result: 5 passed, 0 failed.**

These tests verify basic module execution and expected outputs. They do not establish predictive accuracy or real-world epidemiological validity.

---

## 12. Sample Analytical Results

The synthetic demonstration dataset currently produces:

- 216 observations.
- 3 districts.
- 3 disease categories.
- 26 unusual observations flagged in the current anomaly detection configuration.
- Six-month forecasting capability.
- District-level geographical visualization.
- Seasonal disease comparisons.
- Rainfall and temperature correlation analysis.
- Automated analytical insights.

These outputs describe the synthetic demonstration dataset and should not be interpreted as real-world epidemiological findings.

---

## 13. Limitations

- Synthetic records do not represent actual disease surveillance.
- Historical EpiClim records are limited and unevenly distributed.
- Forecasting results are experimental.
- Risk categories are generated using demonstration labels.
- Anomaly detection identifies statistical outliers, not confirmed disease outbreaks.
- Weather correlations do not establish causation.
- Automated insights are rule-based.
- Predictive performance has not been established through comprehensive external validation.

Real-world deployment would require verified datasets, robust model validation, privacy safeguards, and public-health expert review.

---

## 14. Future Enhancements

- Integration with additional verified AYUSH and public-health datasets.
- Real-time disease data ingestion.
- Advanced time-series forecasting models.
- Improved machine learning evaluation and backtesting.
- Population-adjusted disease rate analysis.
- More robust geographical risk modeling.
- Integration with real weather APIs.
- Generative AI-based analytical explanations.
- Interactive filtering and customized reporting.
- Expanded automated testing.

---

## 15. Application Screenshots

### 1. Main Dashboard
![Dashboard](screenshots/dashboard.png)

### 2. Disease Trend Analysis
![Disease Trends](screenshots/disease_trends.png)

### 3. Disease Forecasting
![Disease Forecasting](screenshots/disease_forecasting.png)

### 4. Anomaly Detection
![Anomaly Detection](screenshots/anomaly_detection.png)

### 5. Geographical Risk Map
![Geographical Risk Map](screenshots/Geo_risk_map.png)

### 6. Seasonal Disease Analysis
![Seasonal Analysis](screenshots/seasonal_analysis.png)

### 7. Weather Analysis
![Weather Analysis](screenshots/weather_analysis.png)

### 8. AI-Assisted Insights
![AI Insights](screenshots/ai_insights.png)

### 9. AI Analytical Reports
![AI Reports](screenshots/ai_reports.png)

---

## 16. Author and Project Information

**Project Title:** AI-Assisted AYUSH Disease Trend Detection and Public Health Risk Forecasting

**Domain:** Artificial Intelligence, Machine Learning, Data Analytics, and Public Health

**Framework:** Python and Streamlit

**Repository:**  
https://github.com/P188-raheena/AYUSH-AI-Disease-Forecasting

**Live Application:**  
https://ayush-ai-disease-forecasting-aubdpctqsefvulbcv7h8ge.streamlit.app/

---

## 17. License

This project is intended for academic learning, experimentation, and demonstration purposes.