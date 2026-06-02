from __future__ import annotations
import argparse
from pathlib import Path
from typing import List, Dict, Any, Optional
import json

import pandas as pd

from .utils import project_root, ensure_dir, basic_df_profile, write_markdown
from .datasets import load_dataset, get_dataset_registry
from .preprocess import preprocess_timeseries
from .analytics import compute_kpis, numeric_correlation, schema_and_missing, summarize_value_distribution
from .model_anomaly import isolation_forest_anomaly_detection
from .viz import (
    save_trend_plot,
    save_distribution_plot,
    save_anomaly_plot,
    save_corr_heatmap,
    save_dashboard_summary,
)

def build_summary_md(
    dataset_key: str,
    dataset_name: str,
    raw_profile: Dict[str, Any],
    prep_notes: Dict[str, str],
    kpis: Dict[str, Any],
    dist: Dict[str, Any],
    anomalies: Optional[Dict[str, Any]],
    produced_files: List[str],
) -> str:
    lines: List[str] = []
    lines.append(f"# OmniArena Mini-Project Summary ({dataset_key})")
    lines.append("")
    lines.append(f"**Dataset:** {dataset_name}")
    lines.append("")
    lines.append("## 1) Dataset loading + inspection")
    lines.append("")
    lines.append(f"- Shape: {raw_profile.get('shape')}")
    lines.append(f"- Columns: {raw_profile.get('columns')}")
    lines.append(f"- Missing values: {raw_profile.get('missing')}")
    lines.append("")
    lines.append("## 2) Preprocessing + feature engineering")
    lines.append("")
    for k, v in prep_notes.items():
        lines.append(f"- {k}: {v}")
    lines.append("")
    lines.append("## 3) Baseline analytics for dashboard")
    lines.append("")
    lines.append("### KPI snapshot")
    for k, v in kpis.items():
        lines.append(f"- {k}: {v}")
    lines.append("")
    lines.append("### Value distribution (quantiles)")
    for k, v in dist.items():
        lines.append(f"- {k}: {v:.4f}")
    lines.append("")
    if anomalies:
        lines.append("## 4) ML component: anomaly detection (Isolation Forest)")
        lines.append("")
        for k, v in anomalies.items():
            lines.append(f"- {k}: {v}")
        lines.append("")
    lines.append("## 5) Generated outputs")
    lines.append("")
    for f in produced_files:
        lines.append(f"- {f}")
    lines.append("")
    return "\n".join(lines)

def run_one(dataset_key: str, outputs_dir: Path, data_dir: Path, freq: str, contamination: float) -> Dict[str, Any]:
    df_raw, info = load_dataset(dataset_key, data_dir=data_dir)

    # 1) Inspection
    raw_profile = basic_df_profile(df_raw)

    # 2) Preprocess
    prep = preprocess_timeseries(df_raw, freq=freq)
    df_clean = prep.df_clean
    df_feat = prep.df_features

    # 3) Analytics
    kpis = compute_kpis(df_clean, value_col="value")
    dist = summarize_value_distribution(df_clean, value_col="value")
    corr = numeric_correlation(df_feat.drop(columns=["timestamp"], errors="ignore"))

    # 4) ML anomaly detection
    # Use engineered features (excluding timestamp and raw value optional)
    feature_cols = [c for c in df_feat.columns if c not in ("timestamp",)]
    # ensure numeric only
    feature_cols = [c for c in feature_cols if pd.api.types.is_numeric_dtype(df_feat[c])]
    anom_res = isolation_forest_anomaly_detection(df_feat, feature_cols=feature_cols, contamination=contamination)

    # 5) Visuals
    prefix = dataset_key
    produced = []

    trend_png = outputs_dir / f"{prefix}_trend.png"
    save_trend_plot(df_clean, trend_png, title=f"{info.name} - Trend (resampled {freq})")
    produced.append(trend_png.name)

    dist_png = outputs_dir / f"{prefix}_distribution.png"
    save_distribution_plot(df_clean, dist_png, title=f"{info.name} - Distribution")
    produced.append(dist_png.name)

    anom_png = outputs_dir / f"{prefix}_anomalies.png"
    save_anomaly_plot(anom_res.df_scored, anom_png, title=f"{info.name} - Anomaly Markers (Isolation Forest)")
    produced.append(anom_png.name)

    corr_png = outputs_dir / f"{prefix}_correlation.png"
    save_corr_heatmap(corr, corr_png, title=f"{info.name} - Correlation (features)")
    produced.append(corr_png.name)

    dash_png = outputs_dir / f"{prefix}_dashboard_summary.png"
    save_dashboard_summary(
        kpis=kpis,
        df_trend=df_clean,
        df_scored=anom_res.df_scored,
        corr=corr,
        out_path=dash_png,
        title=f"Dashboard Summary - {info.name}",
    )
    produced.append(dash_png.name)

    # Summary report
    summary_md_path = outputs_dir / f"{prefix}_summary_report.md"
    anomalies = {"n_anomalies": anom_res.n_anomalies, **anom_res.params}
    md = build_summary_md(
        dataset_key=dataset_key,
        dataset_name=info.name,
        raw_profile=raw_profile,
        prep_notes=prep.notes,
        kpis=kpis,
        dist=dist,
        anomalies=anomalies,
        produced_files=produced,
    )
    write_markdown(summary_md_path, md)
    produced.append(summary_md_path.name)

    return {
        "dataset_key": dataset_key,
        "dataset_name": info.name,
        "produced_files": produced,
        "kpis": kpis,
        "anomalies": anomalies,
    }

def main():
    ap = argparse.ArgumentParser(description="OmniArena mini-project pipeline: inspection, preprocessing, analytics, anomaly detection, and visuals.")
    ap.add_argument("--dataset", type=str, default="all", help="Dataset key: nab, opsd, or all")
    ap.add_argument("--freq", type=str, default="D", help="Resampling frequency for time series (e.g., D, H).")
    ap.add_argument("--contamination", type=float, default=0.01, help="IsolationForest contamination fraction.")
    args = ap.parse_args()

    root = project_root()
    data_dir = root / "data"
    outputs_dir = ensure_dir(root / "outputs")

    reg = get_dataset_registry(data_dir)
    keys = ["nab", "opsd"] if args.dataset == "all" else [args.dataset]

    results = []
    for k in keys:
        if k not in reg:
            raise ValueError(f"Unknown dataset key '{k}'. Use one of: {list(reg.keys())} or 'all'")
        try:
            print(f"Running pipeline for dataset: {k}")
            results.append(run_one(k, outputs_dir=outputs_dir, data_dir=data_dir, freq=args.freq, contamination=args.contamination))
        except FileNotFoundError as e:
            # Fallback mode: skip missing dataset
            print(f"[WARN] {e}")
            print(f"[WARN] Skipping '{k}'. (Pipeline still succeeds if at least one dataset is available.)")

    # Combined summary
    combined_path = outputs_dir / "summary_report.md"
    lines = ["# OmniArena Mini-Project Combined Summary", ""]
    if not results:
        lines.append("No datasets were processed. Please download at least one dataset (see data/README.md).")
    else:
        for r in results:
            lines.append(f"## Dataset: {r['dataset_name']} ({r['dataset_key']})")
            lines.append("")
            lines.append(f"- KPI last_value: {r['kpis'].get('last_value')}")
            lines.append(f"- KPI mean: {r['kpis'].get('mean')}")
            lines.append(f"- Detected anomalies: {r['anomalies'].get('n_anomalies')}")
            lines.append(f"- Files: {', '.join(r['produced_files'])}")
            lines.append("")
        lines.append("## Notes")
        lines.append("- Per-dataset details are in outputs/<dataset>_summary_report.md")
    write_markdown(combined_path, "\n".join(lines))
    print(f"Wrote combined report -> {combined_path}")

if __name__ == "__main__":
    main()
