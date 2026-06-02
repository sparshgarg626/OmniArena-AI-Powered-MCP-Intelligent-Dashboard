from __future__ import annotations
from dataclasses import dataclass
from typing import Dict, Any, List
import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler

@dataclass
class AnomalyResult:
    df_scored: pd.DataFrame
    anomaly_mask: np.ndarray
    n_anomalies: int
    params: Dict[str, Any]

def isolation_forest_anomaly_detection(
    df_features: pd.DataFrame,
    feature_cols: List[str],
    contamination: float = 0.01,
    random_state: int = 42,
) -> AnomalyResult:
    X = df_features[feature_cols].astype(float).values
    scaler = StandardScaler()
    Xs = scaler.fit_transform(X)

    model = IsolationForest(
        n_estimators=200,
        contamination=contamination,
        random_state=random_state,
        n_jobs=-1,
    )
    pred = model.fit_predict(Xs)  # -1 = anomaly
    scores = -model.decision_function(Xs)  # higher => more anomalous

    df_out = df_features.copy()
    df_out["anomaly_iforest"] = (pred == -1).astype(int)
    df_out["anomaly_score"] = scores

    mask = (pred == -1)
    return AnomalyResult(
        df_scored=df_out,
        anomaly_mask=mask,
        n_anomalies=int(mask.sum()),
        params={"contamination": contamination, "n_estimators": 200, "random_state": random_state},
    )
