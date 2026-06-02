import streamlit as st
import pandas as pd
import plotly.express as px
import sys
from pathlib import Path

# --------------------------------------------------
# PROJECT PATH FIX
# --------------------------------------------------

project_root = Path(__file__).resolve().parent.parent
sys.path.append(str(project_root))

from src.dashboard_utils import get_kpis
from src.anomaly_dashboard import detect_anomalies
from src.forecast import generate_forecast
from src.database import create_db
from src.database import insert_log

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="OmniArena Dashboard",
    page_icon="🎯",
    layout="wide"
)

# --------------------------------------------------
# TITLE
# --------------------------------------------------

st.title("🎯 OmniArena: AI-Powered MCP Intelligent Dashboard")

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

dataset = st.sidebar.selectbox(
    "Select Dataset",
    ["NAB", "OPSD"]
)

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

if dataset == "NAB":
    file_path = "data/nab/nyc_taxi.csv"
else:
    file_path = "data/opsd/opsd_germany_daily.csv"

df = pd.read_csv(file_path)

# --------------------------------------------------
# NUMERIC COLUMNS
# --------------------------------------------------

numeric_cols = df.select_dtypes(include="number").columns

if len(numeric_cols) == 0:
    st.error("No numeric columns found.")
    st.stop()

value_col = numeric_cols[0]

# --------------------------------------------------
# KPI SECTION
# --------------------------------------------------

kpis = get_kpis(df, value_col)

st.subheader("📊 Key Performance Indicators")

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Records", f"{kpis['Total Records']:,}")
col2.metric("Mean", kpis["Mean"])
col3.metric("Maximum", kpis["Maximum"])
col4.metric("Minimum", kpis["Minimum"])
col5.metric("Std Dev", kpis["Std Dev"])

# --------------------------------------------------
# DATASET PREVIEW
# --------------------------------------------------

st.subheader("📁 Dataset Preview")

st.dataframe(
    df.head(),
    use_container_width=True
)

# --------------------------------------------------
# STATISTICS
# --------------------------------------------------

st.subheader("📈 Statistics")

st.dataframe(
    df.describe(),
    use_container_width=True
)

# --------------------------------------------------
# COLUMN SELECTION
# --------------------------------------------------

selected_col = st.selectbox(
    "Select Column",
    numeric_cols
)

# --------------------------------------------------
# TREND CHART
# --------------------------------------------------

st.subheader(f"📉 {selected_col} Trend")

fig_trend = px.line(
    df,
    y=selected_col,
    title=f"{selected_col} Trend Analysis"
)

st.plotly_chart(
    fig_trend,
    use_container_width=True
)

# --------------------------------------------------
# DISTRIBUTION CHART
# --------------------------------------------------

st.subheader(f"📊 {selected_col} Distribution")

fig_hist = px.histogram(
    df,
    x=selected_col,
    nbins=40,
    title=f"{selected_col} Distribution"
)

st.plotly_chart(
    fig_hist,
    use_container_width=True
)

# --------------------------------------------------
# CORRELATION HEATMAP
# --------------------------------------------------

st.subheader("🔥 Correlation Heatmap")

corr_df = df.select_dtypes(include="number")

if len(corr_df.columns) > 1:

    corr_matrix = corr_df.corr()

    heatmap_fig = px.imshow(
        corr_matrix,
        text_auto=True,
        aspect="auto",
        title="Feature Correlation Matrix"
    )

    st.plotly_chart(
        heatmap_fig,
        use_container_width=True
    )

else:
    st.info(
        "Heatmap requires more than one numeric column."
    )

# --------------------------------------------------
# ANOMALY DETECTION
# --------------------------------------------------

st.subheader("🚨 AI Anomaly Detection")

try:

    anomaly_df = detect_anomalies(
        df,
        selected_col
    )

    anomaly_count = (
        anomaly_df["anomaly_iforest"] == 1
    ).sum()
    
    create_db()

    insert_log(
    dataset,
    anomaly_count   
    )   

    st.metric(
        "Detected Anomalies",
        anomaly_count
    )

    anomalies_only = anomaly_df[
        anomaly_df["anomaly_iforest"] == 1
    ]

    st.dataframe(
        anomalies_only,
        use_container_width=True
    )

    anom_csv = anomalies_only.to_csv(index=False)

    st.download_button(
        label="📥 Download Anomaly Report",
        data=anom_csv,
        file_name=f"{dataset.lower()}_anomaly_report.csv",
        mime="text/csv"
    )

except Exception as e:

    st.error(
        f"Anomaly Detection Error: {e}"
    )

# --------------------------------------------------
# FORECASTING
# --------------------------------------------------

st.subheader("📈 Forecasting")

try:

    forecast_values = generate_forecast(
        df,
        selected_col
    )

    forecast_df = pd.DataFrame({
        "Day": range(
            1,
            len(forecast_values) + 1
        ),
        "Predicted Value": forecast_values
    })

    st.write("Next 30 Predictions")

    st.dataframe(
        forecast_df,
        use_container_width=True
    )

    forecast_csv = forecast_df.to_csv(
        index=False
    )

    st.download_button(
        label="📥 Download Forecast Report",
        data=forecast_csv,
        file_name=f"{dataset.lower()}_forecast_report.csv",
        mime="text/csv"
    )

    forecast_fig = px.line(
        forecast_df,
        x="Day",
        y="Predicted Value",
        title="Forecast Trend"
    )

    st.plotly_chart(
        forecast_fig,
        use_container_width=True
    )

except Exception as e:

    st.error(
        f"Forecasting Error: {e}"
    )

# --------------------------------------------------
# PROJECT SUMMARY
# --------------------------------------------------

st.subheader("📋 Project Summary")

summary_df = pd.DataFrame({
    "Metric": [
        "Dataset",
        "Total Records",
        "Detected Anomalies",
        "Forecast Horizon",
        "Anomaly Model",
        "Forecast Model"
    ],
    "Value": [
        dataset,
        len(df),
        anomaly_count,
        "30 Days",
        "Isolation Forest",
        "Linear Regression"
    ]
})

st.dataframe(
    summary_df,
    use_container_width=True
)

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.success(
    "✅ OmniArena Dashboard Running Successfully"
)