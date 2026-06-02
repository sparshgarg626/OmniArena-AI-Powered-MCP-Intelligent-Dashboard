# OmniArena: AI-Powered MCP Intelligent Dashboard

## Overview

OmniArena is an AI-powered intelligent dashboard designed for real-time data analysis, anomaly detection, forecasting, and interactive visualization. The system integrates machine learning models with a user-friendly Streamlit interface to help users monitor datasets, identify unusual patterns, generate predictions, and download analytical reports.

This project was developed as an MCA Major Project and demonstrates the practical application of Artificial Intelligence, Data Analytics, Machine Learning, and Dashboard Visualization.

---

## Features

### KPI Dashboard

* Total Records
* Mean Value
* Maximum Value
* Minimum Value
* Standard Deviation

### Data Visualization

* Interactive Trend Charts
* Correlation Heatmaps
* Statistical Analysis
* Dataset Preview

### AI-Based Anomaly Detection

* Isolation Forest Algorithm
* Automatic anomaly identification
* Anomaly scoring and reporting

### Forecasting Module

* Linear Regression based prediction
* Next 30 future value forecasts
* Forecast trend visualization

### Database Logging

* SQLite integration
* Stores dataset analysis history
* Maintains anomaly detection logs

### Report Generation

* Downloadable CSV reports
* Forecast results export
* Analytical summaries

---

## Technology Stack

| Component            | Technology    |
| -------------------- | ------------- |
| Frontend             | Streamlit     |
| Programming Language | Python        |
| Data Processing      | Pandas, NumPy |
| Visualization        | Plotly        |
| Machine Learning     | Scikit-Learn  |
| Database             | SQLite        |
| Version Control      | Git & GitHub  |

---

## Project Structure

```text
OmniArena/
│
├── app/
│   └── dashboard.py
│
├── src/
│   ├── analytics.py
│   ├── anomaly_dashboard.py
│   ├── dashboard_utils.py
│   ├── database.py
│   ├── forecast.py
│   ├── preprocess.py
│   ├── model_anomaly.py
│   └── utils.py
│
├── data/
│   ├── nab/
│   └── opsd/
│
├── outputs/
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Datasets Used

### Numenta Anomaly Benchmark (NAB)

* Time-series dataset
* Used for anomaly detection
* Suitable for monitoring and intelligent dashboards

Official Source:
https://github.com/numenta/NAB

### Open Power System Data (OPSD)

* Energy consumption dataset
* Used for forecasting and analytics
* Suitable for trend analysis

Official Source:
https://open-power-system-data.org/

---

## Installation

### Clone Repository

```bash
git clone https://github.com/sparshgarg626/OmniArena-AI-Powered-MCP-Intelligent-Dashboard.git

cd OmniArena-AI-Powered-MCP-Intelligent-Dashboard
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Mac/Linux:

```bash
source venv/bin/activate
```

Windows:

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run the Dashboard

```bash
streamlit run app/dashboard.py
```

The dashboard will open at:

```text
http://localhost:8501
```

---

## Dashboard Modules

### Dataset Selection

Users can choose from available datasets using the sidebar.

### KPI Analytics

Displays important performance indicators of the selected dataset.

### Statistical Summary

Provides descriptive statistical analysis.

### Correlation Heatmap

Shows relationships between numerical variables.

### Anomaly Detection

Uses Isolation Forest to detect unusual observations.

### Forecasting

Predicts future values and visualizes forecast trends.

### Report Download

Allows users to download generated forecast and analysis reports.

---

## Future Enhancements

* LSTM-Based Forecasting
* Prophet Forecasting Model
* Real-Time Kafka Data Streaming
* Cloud Deployment
* Advanced AI Insights
* Multi-User Authentication
* Automated Alert System

---

## Screenshots

Add screenshots of:

1. Dashboard Home
2. KPI Cards
3. Correlation Heatmap
4. Anomaly Detection
5. Forecasting Module
6. Download Report Feature

---

## Author

**Sparsh Garg**

Master of Computer Applications (MCA)

Major Project:
**OmniArena: AI-Powered MCP Intelligent Dashboard**

---

## License

This project is intended for academic and educational purposes.
