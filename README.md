# OmniArena: AI-Powered MCP Intelligent Dashboard

## Project Overview

OmniArena is an AI-powered intelligent dashboard developed to analyze datasets, detect anomalies, forecast future trends, and generate interactive visual insights. The system combines Machine Learning, Data Analytics, Data Visualization, and Database Logging into a unified dashboard built using Streamlit.

The project helps users monitor large datasets, identify abnormal patterns, predict future values, and generate downloadable analytical reports.

This project was developed as an **MCA Major Project** to demonstrate the practical implementation of Artificial Intelligence and Predictive Analytics in intelligent monitoring systems.

---

# Objectives

* Analyze large datasets efficiently
* Generate real-time dashboard insights
* Detect anomalies using Machine Learning
* Forecast future trends and values
* Visualize data through interactive charts
* Store analysis history using SQLite
* Generate downloadable analytical reports

---

# Features

## 📊 KPI Dashboard

The dashboard automatically generates key performance indicators including:

* Total Records
* Mean Value
* Maximum Value
* Minimum Value
* Standard Deviation

---

## 📈 Data Visualization

Interactive visualizations help users understand dataset behavior:

* Dataset Preview
* Statistical Summary
* Trend Analysis
* Correlation Heatmaps
* Interactive Charts

---

## 🤖 AI-Based Anomaly Detection

The anomaly detection module uses the Isolation Forest algorithm to identify unusual patterns within the dataset.

### Implemented Features

* Isolation Forest Model
* Anomaly Score Calculation
* Automatic Detection
* Anomaly Summary
* Downloadable Anomaly Report

---

## 🔮 Forecasting Module

The forecasting module predicts future values using Machine Learning.

### Implemented Features

* Linear Regression Forecasting
* Next 30-Day Prediction
* Forecast Visualization
* Forecast Report Download

---

## 🗄️ Database Logging

SQLite is used for maintaining project history.

### Features

* Dataset Logging
* Anomaly Count Storage
* Historical Analysis Records
* Persistent Local Database

---

## 📄 Report Generation

The dashboard supports downloadable reports.

### Available Reports

* Forecast Report (CSV)
* Anomaly Report (CSV)
* Dataset Analysis Summary

---

# 🛠️ Technology Stack

| Component            | Technology         |
| -------------------- | ------------------ |
| Programming Language | Python             |
| Frontend Dashboard   | Streamlit          |
| Data Processing      | Pandas, NumPy      |
| Machine Learning     | Scikit-Learn       |
| Forecasting          | Linear Regression  |
| Anomaly Detection    | Isolation Forest   |
| Visualization        | Plotly, Matplotlib |
| Database             | SQLite             |
| Version Control      | Git & GitHub       |

---

# 🏗️ System Architecture

```text
User/Admin
     │
     ▼
Dashboard Interface
     │
     ▼
Dataset Loading
     │
     ▼
Data Preprocessing
     │
     ▼
Feature Engineering
     │
     ▼
Analytics Layer
 ┌──────────────┬───────────────┐
 │              │               │
 ▼              ▼               ▼
KPIs      Correlation      Statistics
 │
 ▼
Machine Learning Layer
 ┌─────────────────────┬─────────────────────┐
 │                     │
 ▼                     ▼
Anomaly Detection   Forecasting
(Isolation Forest)  (Linear Regression)
 │                     │
 └──────────┬──────────┘
            ▼
      SQLite Logging
            ▼
      Report Generation
            ▼
      Dashboard Output
```

---

# 🖼️ Methodology Diagram

Add the file below inside:

```text
assets/methodology.png
```

Then display it:

```markdown
![Methodology](assets/methodology.png)
```

---

# 📂 Project Structure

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
│   ├── datasets.py
│   └── utils.py
│
├── data/
│   ├── nab/
│   └── opsd/
│
├── outputs/
│
├── assets/
│   ├── dashboard_home.png
│   ├── heatmap.png
│   ├── anomaly_detection.png
│   ├── forecasting.png
│   └── methodology.png
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

# 📊 Datasets Used

## 1. Numenta Anomaly Benchmark (NAB)

Purpose:

* Time-Series Analysis
* Anomaly Detection
* Intelligent Monitoring

Official Source:

https://github.com/numenta/NAB

---

## 2. Open Power System Data (OPSD)

Purpose:

* Forecasting
* Trend Analysis
* Dashboard Analytics

Official Source:

https://open-power-system-data.org/

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/sparshgarg626/OmniArena-AI-Powered-MCP-Intelligent-Dashboard.git

cd OmniArena-AI-Powered-MCP-Intelligent-Dashboard
```

## Create Virtual Environment

```bash
python -m venv venv
```

## Activate Environment

### Mac/Linux

```bash
source venv/bin/activate
```

### Windows

```bash
venv\Scripts\activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Run Dashboard

```bash
streamlit run app/dashboard.py
```

Dashboard URL:

```text
http://localhost:8501
```

---

# 📷 Dashboard Screenshots

## Dashboard Overview

```markdown
![Dashboard](assets/dashboard_home.png)
```

## Correlation Heatmap

```markdown
![Heatmap](assets/heatmap.png)
```

## AI Anomaly Detection

```markdown
![Anomaly Detection](assets/anomaly_detection.png)
```

## Forecasting Module

```markdown
![Forecasting](assets/forecasting.png)
```

---

# 📈 Current Project Status

| Module              | Status            |
| ------------------- | ----------------- |
| KPI Dashboard       | ✅ Implemented     |
| Data Visualization  | ✅ Implemented     |
| Correlation Heatmap | ✅ Implemented     |
| Anomaly Detection   | ✅ Implemented     |
| Forecasting         | ✅ Implemented     |
| Report Generation   | ✅ Implemented     |
| SQLite Logging      | ✅ Implemented     |
| GitHub Repository   | ✅ Implemented     |
| Real-Time Streaming | ..Future Scope |
| Kafka Integration   | ..Future Scope |
| LSTM/GRU Models     | ..Future Scope |
| Cloud Deployment    | ..Future Scope |

---

# 🔮 Future Enhancements

* Real-Time Data Streaming
* Apache Kafka Integration
* LSTM Forecasting
* GRU Forecasting
* Prophet Forecasting
* DBSCAN Clustering
* Cloud Deployment
* Multi-User Authentication
* Email Alert System
* Advanced AI Insights

---

# 👨‍💻 Author

**Sparsh Garg**

Bachelor of Computer Applications (BCA) + Master of Computer Applications (MCA) 

Major Project:

**OmniArena: AI-Powered MCP Intelligent Dashboard**
