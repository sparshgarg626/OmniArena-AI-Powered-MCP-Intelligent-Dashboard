from __future__ import annotations
from dataclasses import dataclass
from pathlib import Path
from typing import Optional, Tuple, Dict
import pandas as pd

from .utils import read_timeseries_csv, project_root

@dataclass
class DatasetInfo:
    name: str
    expected_path: Path
    datetime_col: str
    value_col: str
    description: str

def get_dataset_registry(data_dir: Path) -> Dict[str, DatasetInfo]:
    return {
        "nab": DatasetInfo(
            name="Numenta Anomaly Benchmark (NAB) - NYC Taxi (sample)",
            expected_path=data_dir / "nab" / "nyc_taxi.csv",
            datetime_col="timestamp",
            value_col="value",
            description="Streaming/telemetry-style time series with known anomaly causes; used widely for anomaly detection baselines.",
        ),
        "opsd": DatasetInfo(
            name="Open Power System Data (OPSD) - Germany Daily (sample)",
            expected_path=data_dir / "opsd" / "opsd_germany_daily.csv",
            datetime_col="Date",
            value_col="Consumption",
            description="Daily electricity consumption and renewable generation totals; suitable for operational KPI/trend dashboards.",
        ),
        "mimic_iv_optional": DatasetInfo(
            name="MIMIC-IV (optional loader) - requires PhysioNet access",
            expected_path=data_dir / "mimic_iv" / "README_PLACEHOLDER.txt",
            datetime_col="",
            value_col="",
            description="Clinical events/time-series; not auto-downloaded due to access requirements. Loader left as placeholder.",
        ),
    }

def load_dataset(key: str, data_dir: Path) -> Tuple[pd.DataFrame, DatasetInfo]:
    reg = get_dataset_registry(data_dir)
    if key not in reg:
        raise ValueError(f"Unknown dataset key '{key}'. Available: {list(reg.keys())}")

    info = reg[key]
    if not info.expected_path.exists():
        raise FileNotFoundError(
            f"Expected file not found: {info.expected_path}.\n"
            f"See data/README.md for download steps, or run: python -m src.download_data"
        )

    if key == "nab":
        # The downloaded NAB sample is already a small CSV with columns timestamp,value.
        df = read_timeseries_csv(info.expected_path, datetime_col="timestamp", value_col="value", tz=None)
        return df, info

    if key == "opsd":
        df = pd.read_csv(info.expected_path)
        # Standardize to timestamp/value
        df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
        df = df.dropna(subset=["Date"]).sort_values("Date")
        df["Consumption"] = pd.to_numeric(df["Consumption"], errors="coerce")
        df = df.rename(columns={"Date": "timestamp", "Consumption": "value"})
        df = df[["timestamp", "value"]]
        return df, info

    # Optional placeholder
    raise NotImplementedError("MIMIC-IV loader is not included because PhysioNet access is required.")
