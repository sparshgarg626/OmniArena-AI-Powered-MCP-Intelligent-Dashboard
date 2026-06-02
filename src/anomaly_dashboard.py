from src.model_anomaly import isolation_forest_anomaly_detection

def detect_anomalies(df, value_col):

    feature_df = df[[value_col]].copy()

    result = isolation_forest_anomaly_detection(
        feature_df,
        feature_cols=[value_col],
        contamination=0.02
    )

    return result.df_scored