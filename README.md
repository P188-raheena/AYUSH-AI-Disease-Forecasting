\# AI-Assisted AYUSH Disease Trend Detection \& Public Health Risk Forecasting

## 🚀 Live Demo

**[Launch AYUSH AI Application](https://ayush-ai-disease-forecasting-aubdpctqsefvulbcv7h8ge.streamlit.app/)**

Explore the interactive application featuring:
- Disease Trend Analysis
- Machine Learning Risk Prediction
- Six-Month Disease Forecasting
- Anomaly Detection
- Geographical Risk Visualization
- Seasonal and Weather Analysis
- AI-Assisted Insights
- Automated PDF Reports

> **Disclaimer:** This application uses synthetic demonstration data. Results are not real-world health predictions.


\### An Intelligent Disease Monitoring and Predictive Analytics Dashboard Using Machine Learning



!\[Python](https://img.shields.io/badge/Python-3.x-blue)

!\[Machine Learning](https://img.shields.io/badge/Domain-Machine%20Learning-orange)

!\[Streamlit](https://img.shields.io/badge/Framework-Streamlit-red)

!\[Status](https://img.shields.io/badge/Project-Active-success)



\## Overview



The \*\*AI-Assisted AYUSH Disease Trend Detection and Public Health Risk Forecasting System\*\* is a data analytics and machine learning application designed to demonstrate how historical disease data can be analyzed to identify trends, detect unusual patterns, forecast future cases, and explore geographical and seasonal variations.



The project combines machine learning algorithms, statistical forecasting, data visualization, and automated analytical insights in an interactive dashboard built using Streamlit.



The system aims to demonstrate how data-driven approaches can support disease surveillance research and public-health monitoring workflows.



> \*\*Important:\*\* This is an academic prototype using synthetic demonstration data. Its outputs are not actual disease surveillance findings, verified medical predictions, or public-health alerts.



\---



\## Problem Statement



Monitoring disease patterns across geographical regions and different seasons requires analyzing large amounts of historical data.



Manual analysis can make it difficult to:

\- Identify changing disease trends.

\- Detect unusual increases or decreases in reported cases.

\- Understand geographical variations.

\- Explore seasonal disease patterns.

\- Estimate future case patterns.

\- Present analytical findings in an understandable format.



This project addresses these challenges through an integrated analytical dashboard that demonstrates machine learning and statistical techniques for disease data analysis.



\---



\## Project Objectives



1\. Analyze historical disease patterns across multiple districts.

2\. Identify increasing, decreasing, and stable disease trends.

3\. Forecast disease case patterns for future months.

4\. Classify demonstration risk categories using machine learning.

5\. Detect unusual observations using anomaly detection.

6\. Visualize district-level disease distribution on an interactive map.

7\. Analyze seasonal variations in disease cases.

8\. Explore statistical relationships between weather and disease cases.

9\. Generate automated analytical insights.

10\. Export analytical results as PDF and CSV reports.



\---



\## Key Features



\### 1. Interactive Dashboard

\- Overall disease case statistics.

\- District-wise and disease-wise summaries.

\- Interactive charts and visualizations.

\- Key analytical indicators.



\### 2. Disease Trend Analysis

\- Historical disease pattern analysis.

\- Month-wise comparisons.

\- Growth percentage calculations.

\- Increasing, decreasing, and stable trend classification.



\### 3. Disease Forecasting

\- Time-series forecasting using Exponential Smoothing.

\- Six-month demonstration forecast.

\- Forecast visualization.



\### 4. Machine Learning Risk Prediction

\- Random Forest classification.

\- Demonstration risk categorization.

\- Risk distribution visualization.



\### 5. Anomaly Detection

\- Isolation Forest algorithm.

\- Identification of unusual case observations.

\- Normal versus anomalous record classification.



\### 6. Geographical Risk Visualization

\- Interactive Folium map.

\- District-level case distribution.

\- Geographical visualization of demonstration risk categories.



\### 7. Seasonal Disease Analysis

Analysis across four seasons:

\- Winter

\- Summer

\- Monsoon

\- Post-Monsoon



\### 8. Weather Analysis

\- Rainfall analysis.

\- Temperature analysis.

\- Pearson correlation analysis.

\- Weather and disease data visualization.



\### 9. Automated AI-Assisted Insights

\- Automated disease trend observations.

\- District-level analytical summaries.

\- Seasonal pattern observations.

\- Weather correlation insights.

\- Anomaly summaries.



The current implementation uses rule-based automated analysis rather than a generative AI model.



\### 10. Report Generation

\- Downloadable PDF analytical reports.

\- CSV export functionality.

\- Structured presentation of analytical findings.



\---



\## Technology Stack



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

| Dataset Format | CSV |



\---



\## System Architecture



```text

&#x20;             Synthetic Disease Dataset

&#x20;                        |

&#x20;                        v

&#x20;               Data Preprocessing

&#x20;                        |

&#x20;                        v

&#x20;             Data Cleaning \& Validation

&#x20;                        |

&#x20;         +--------------+--------------+

&#x20;         |              |              |

&#x20;         v              v              v

&#x20;    Trend Analysis  Forecasting   Risk Prediction

&#x20;         |              |              |

&#x20;         v              v              v

&#x20;    Trend Results   Future Cases   Risk Categories

&#x20;         |              |              |

&#x20;         +--------------+--------------+

&#x20;                        |

&#x20;            +-----------+-----------+

&#x20;            |           |           |

&#x20;            v           v           v

&#x20;       Anomaly      Seasonal     Weather

&#x20;       Detection    Analysis     Analysis

&#x20;            |           |           |

&#x20;            +-----------+-----------+

&#x20;                        |

&#x20;                        v

&#x20;              Automated Insights

&#x20;                        |

&#x20;                        v

&#x20;             Interactive Streamlit

&#x20;                   Dashboard

&#x20;                        |

&#x20;             +----------+----------+

&#x20;             |                     |

&#x20;             v                     v

&#x20;         PDF Reports           CSV Exports

```



\---



\## Machine Learning and Analytical Methods



| Method | Application |

|---|---|

| Random Forest Classifier | Demonstration risk classification |

| Isolation Forest | Unusual observation detection |

| Exponential Smoothing | Time-series forecasting |

| Statistical Trend Analysis | Disease trend identification |

| Pearson Correlation | Weather relationship analysis |

| Rule-Based Analysis | Automated insights generation |



\---



\## Dataset Description



The project currently uses a synthetically generated dataset for demonstration and testing.



\### Dataset Statistics



| Attribute | Details |

|---|---|

| Total Records | 216 |

| Districts | 3 |

| Disease Categories | 3 |

| Time Period | January 2024 – December 2025 |

| Total Synthetic Cases | 18,532 |

| Missing Values | 0 |



\### Districts

\- Hyderabad

\- Medchal

\- Rangareddy



\### Disease Categories

\- Respiratory Infection

\- Digestive Disorder

\- Skin Disease



\### Dataset Features



| Feature | Description |

|---|---|

| Date | Monthly observation date |

| District | District name |

| State | State name |

| Disease | Disease category |

| Cases | Number of synthetic cases |

| Latitude | Geographical latitude |

| Longitude | Geographical longitude |

| Rainfall | Synthetic rainfall measurement |

| Temperature | Synthetic temperature measurement |



\---



\## Project Structure



```text

AYUSH-AI/

│

├── app.py

├── requirements.txt

├── README.md

│

├── data/

│   ├── generate\_dataset.py

│   └── ayush\_data.csv

│

├── modules/

│   ├── preprocessing.py

│   ├── trend\_analysis.py

│   ├── forecasting.py

│   ├── risk\_prediction.py

│   ├── anomaly\_detection.py

│   ├── geo\_map.py

│   ├── season\_weather.py

│   └── ai\_insights.py

│

├── models/

├── database/

└── reports/

```



\---



\## Installation and Execution



\### Prerequisites



\- Python 3.10 or later recommended.

\- Git.

\- Visual Studio Code or another Python IDE.



\### 1. Clone the Repository



```bash

git clone YOUR\_GITHUB\_REPOSITORY\_URL

```



\### 2. Navigate to the Project



```bash

cd AYUSH-AI

```



\### 3. Create a Virtual Environment



```bash

python -m venv venv

```



\### 4. Activate the Environment



\*\*Windows:\*\*



```cmd

venv\\Scripts\\activate

```



\*\*Linux / macOS:\*\*



```bash

source venv/bin/activate

```



\### 5. Install Dependencies



```bash

pip install -r requirements.txt

```



\### 6. Run the Application



```bash

streamlit run app.py

```



Open the application:



```text

http://localhost:8501

```



\---



\## Sample Analytical Results



The current synthetic demonstration dataset produces the following outputs:



\- 216 processed observations.

\- Nine district-disease combinations analyzed.

\- 26 unusual observations flagged by the anomaly detection module.

\- Six-month forecasting capability.

\- District-level geographical visualization.

\- Seasonal disease comparisons.

\- Rainfall and temperature correlation analysis.

\- Automated analytical insights.



These results describe the current demonstration dataset and should not be interpreted as real-world epidemiological findings.



\---



\## Future Enhancements



\- Integration with verified AYUSH and public-health datasets.

\- Real-time disease data ingestion.

\- Advanced time-series forecasting models.

\- Improved machine learning evaluation.

\- More robust geographical risk modeling.

\- Integration with real weather APIs.

\- Generative AI-based analytical explanations.

\- Interactive filtering and customized reporting.

\- Deployment on a cloud platform.



\---



\## Limitations



\- The current dataset is synthetic.

\- Forecasting results are experimental.

\- Risk categories are generated using demonstration labels.

\- Anomaly detection identifies statistical outliers, not confirmed disease outbreaks.

\- Weather correlations do not establish causation.

\- Automated insights are rule-based.



Real-world deployment would require verified data, appropriate validation, privacy safeguards, and public-health expert review.



\---



\## Author



\*\*Project:\*\* AI-Assisted AYUSH Disease Trend Detection and Public Health Risk Forecasting



\*\*Domain:\*\* Artificial Intelligence | Machine Learning | Data Analytics | Public Health



\*\*Framework:\*\* Python and Streamlit



\---



\## License



This project is intended for academic learning, experimentation, and demonstration purposes.

## 📸 Application Screenshots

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