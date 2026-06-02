from __future__ import annotations
from typing import Dict, Any, List, Tuple
import numpy as np
import pandas as pd

def compute_kpis(df: pd.DataFrame, value_col: str = "value") -> Dict[str, Any]:
    # Lightweight KPIs that make sense for dashboards
    v = df[value_col].astype(float)
    kpis: Dict[str, Any] = {}
    kpis["count_points"] = int(v.shape[0])
    kpis["mean"] = float(np.nanmean(v))
    kpis["median"] = float(np.nanmedian(v))
    kpis["std"] = float(np.nanstd(v))
    kpis["min"] = float(np.nanmin(v))
    kpis["max"] = float(np.nanmax(v))
    kpis["last_value"] = float(v.iloc[-1])
    # simple trend: last 7-day change
    if v.shape[0] >= 8:
        kpis["delta_7"] = float(v.iloc[-1] - v.iloc[-8])
        kpis["pct_change_7"] = float((v.iloc[-1] - v.iloc[-8]) / (v.iloc[-8] + 1e-9) * 100.0)
    else:
        kpis["delta_7"] = None
        kpis["pct_change_7"] = None
    return kpis

def numeric_correlation(df: pd.DataFrame) -> pd.DataFrame:
    num = df.select_dtypes(include="number").copy()
    if num.shape[1] < 2:
        return pd.DataFrame()
    return num.corr(numeric_only=True)

def schema_and_missing(df: pd.DataFrame) -> Dict[str, Any]:
    return {
        "columns": list(df.columns),
        "dtypes": {c: str(t) for c, t in df.dtypes.items()},
        "missing": {c: int(df[c].isna().sum()) for c in df.columns},
    }

def summarize_value_distribution(df: pd.DataFrame, value_col: str = "value") -> Dict[str, Any]:
    s = df[value_col].astype(float)
    return {
        "p01": float(s.quantile(0.01)),
        "p05": float(s.quantile(0.05)),
        "p25": float(s.quantile(0.25)),
        "p50": float(s.quantile(0.50)),
        "p75": float(s.quantile(0.75)),
        "p95": float(s.quantile(0.95)),
        "p99": float(s.quantile(0.99)),
    }
