from __future__ import annotations
import os
from pathlib import Path
from typing import Dict, Any, Optional, Tuple
import pandas as pd

def project_root() -> Path:
    # This file lives in <root>/src/utils.py
    return Path(__file__).resolve().parents[1]

def ensure_dir(p: Path) -> Path:
    p.mkdir(parents=True, exist_ok=True)
    return p

def read_timeseries_csv(
    path: Path,
    datetime_col: str,
    value_col: str,
    tz: Optional[str] = None,
) -> pd.DataFrame:
    df = pd.read_csv(path)
    if datetime_col not in df.columns:
        raise ValueError(f"Missing datetime column '{datetime_col}' in {path.name}. Columns: {list(df.columns)}")
    if value_col not in df.columns:
        raise ValueError(f"Missing value column '{value_col}' in {path.name}. Columns: {list(df.columns)}")

    df = df[[datetime_col, value_col]].copy()
    df[datetime_col] = pd.to_datetime(df[datetime_col], errors="coerce", utc=True)
    # If tz is provided, convert for display/aggregation; internal stays consistent
    if tz:
        df[datetime_col] = df[datetime_col].dt.tz_convert(tz)
    df = df.dropna(subset=[datetime_col])
    df = df.sort_values(datetime_col)
    df = df.rename(columns={datetime_col: "timestamp", value_col: "value"})
    df["value"] = pd.to_numeric(df["value"], errors="coerce")
    return df

def basic_df_profile(df: pd.DataFrame) -> Dict[str, Any]:
    profile: Dict[str, Any] = {}
    profile["shape"] = {"rows": int(df.shape[0]), "cols": int(df.shape[1])}
    profile["columns"] = list(df.columns)
    profile["dtypes"] = {c: str(t) for c, t in df.dtypes.items()}
    profile["missing"] = {c: int(df[c].isna().sum()) for c in df.columns}
    # summary for numeric columns
    num_cols = df.select_dtypes(include="number").columns.tolist()
    if num_cols:
        desc = df[num_cols].describe().T
        profile["numeric_summary"] = desc.round(4).to_dict(orient="index")
    return profile

def write_markdown(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8")
