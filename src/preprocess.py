from __future__ import annotations
from dataclasses import dataclass
from typing import Dict, Tuple
import numpy as np
import pandas as pd

@dataclass
class PreprocessResult:
    df_raw: pd.DataFrame
    df_clean: pd.DataFrame
    df_features: pd.DataFrame
    notes: Dict[str, str]

def preprocess_timeseries(
    df: pd.DataFrame,
    freq: str = "D",
    value_col: str = "value",
    ts_col: str = "timestamp",
    fill_method: str = "interpolate",
) -> PreprocessResult:
    # Expect columns: timestamp (datetime) + value (numeric)
    out_notes: Dict[str, str] = {}

    df0 = df.copy()
    df0 = df0.dropna(subset=[ts_col]).sort_values(ts_col)
    # If timezone-aware, resample works; if not, still fine.
    df0 = df0.set_index(ts_col)

    # Basic cleanup: coerce numeric
    df0[value_col] = pd.to_numeric(df0[value_col], errors="coerce")
    out_notes["coerce_numeric"] = "Converted value column to numeric with coercion (non-numeric -> NaN)."

    # Resample to a regular grid
    df_rs = df0[[value_col]].resample(freq).mean()
    out_notes["resample"] = f"Resampled to frequency={freq} using mean aggregation."

    # Handle missing values
    missing_before = int(df_rs[value_col].isna().sum())
    if fill_method == "ffill":
        df_filled = df_rs.copy()
        df_filled[value_col] = df_filled[value_col].ffill()
        out_notes["missing_fill"] = "Filled missing values using forward-fill."
    else:
        df_filled = df_rs.copy()
        # interpolate + fallback ffill/bfill for edges
        df_filled[value_col] = df_filled[value_col].interpolate(method="time").ffill().bfill()
        out_notes["missing_fill"] = "Filled missing values using time interpolation, then ffill/bfill for edges."

    missing_after = int(df_filled[value_col].isna().sum())
    out_notes["missing_counts"] = f"Missing before fill: {missing_before}; after fill: {missing_after}."

    df_clean = df_filled.reset_index().rename(columns={ts_col: "timestamp"})

    # Feature engineering (dashboard-friendly)
    feat = df_clean.copy()
    feat["dayofweek"] = feat["timestamp"].dt.dayofweek.astype(int)
    feat["month"] = feat["timestamp"].dt.month.astype(int)
    feat["is_weekend"] = (feat["dayofweek"] >= 5).astype(int)

    # Lag/rolling features (simple baseline)
    feat["lag_1"] = feat[value_col].shift(1)
    feat["lag_7"] = feat[value_col].shift(7)
    feat["roll_mean_7"] = feat[value_col].rolling(7, min_periods=1).mean()
    feat["roll_std_7"] = feat[value_col].rolling(7, min_periods=1).std().fillna(0.0)

    # Drop first few rows where lags are NaN (keep it simple and explicit)
    feat = feat.dropna().reset_index(drop=True)
    out_notes["features"] = "Created calendar, lag (1/7), rolling mean/std (7) features; dropped rows with NaN lags."

    return PreprocessResult(df_raw=df, df_clean=df_clean, df_features=feat, notes=out_notes)
