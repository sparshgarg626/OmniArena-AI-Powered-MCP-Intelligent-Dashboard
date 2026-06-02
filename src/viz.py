from __future__ import annotations
from pathlib import Path
from typing import Dict, Optional
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

def set_plot_style():
    plt.rcParams.update({
        "figure.dpi": 120,
        "savefig.dpi": 160,
        "font.size": 10,
        "axes.titlesize": 12,
        "axes.labelsize": 10,
        "legend.fontsize": 9,
        "axes.grid": True,
        "grid.alpha": 0.25,
        "axes.spines.top": False,
        "axes.spines.right": False,
    })

def save_trend_plot(df: pd.DataFrame, out_path: Path, title: str, value_col: str = "value"):
    set_plot_style()
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(df["timestamp"], df[value_col], linewidth=1.5, label=value_col)
    ax.set_title(title)
    ax.set_xlabel("Time")
    ax.set_ylabel(value_col)
    ax.legend(loc="best")
    ax.xaxis.set_major_locator(mdates.AutoDateLocator())
    ax.xaxis.set_major_formatter(mdates.ConciseDateFormatter(ax.xaxis.get_major_locator()))
    fig.tight_layout()
    fig.savefig(out_path, bbox_inches="tight")
    plt.close(fig)

def save_distribution_plot(df: pd.DataFrame, out_path: Path, title: str, value_col: str = "value"):
    set_plot_style()
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.hist(df[value_col].dropna().astype(float).values, bins=40, alpha=0.9)
    ax.set_title(title)
    ax.set_xlabel(value_col)
    ax.set_ylabel("Count")
    fig.tight_layout()
    fig.savefig(out_path, bbox_inches="tight")
    plt.close(fig)

def save_anomaly_plot(df_scored: pd.DataFrame, out_path: Path, title: str, value_col: str = "value"):
    set_plot_style()
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(df_scored["timestamp"], df_scored[value_col], linewidth=1.3, label=value_col)
    anom = df_scored[df_scored["anomaly_iforest"] == 1]
    ax.scatter(anom["timestamp"], anom[value_col], s=22, label="Anomaly", zorder=5)
    ax.set_title(title)
    ax.set_xlabel("Time")
    ax.set_ylabel(value_col)
    ax.legend(loc="best")
    ax.xaxis.set_major_locator(mdates.AutoDateLocator())
    ax.xaxis.set_major_formatter(mdates.ConciseDateFormatter(ax.xaxis.get_major_locator()))
    fig.tight_layout()
    fig.savefig(out_path, bbox_inches="tight")
    plt.close(fig)

def save_corr_heatmap(corr: pd.DataFrame, out_path: Path, title: str):
    set_plot_style()
    fig, ax = plt.subplots(figsize=(6.5, 5))
    if corr.empty:
        ax.text(0.5, 0.5, "Not enough numeric columns for correlation.", ha="center", va="center")
        ax.set_axis_off()
    else:
        im = ax.imshow(corr.values, aspect="auto")
        ax.set_xticks(range(len(corr.columns)))
        ax.set_yticks(range(len(corr.index)))
        ax.set_xticklabels(corr.columns, rotation=45, ha="right")
        ax.set_yticklabels(corr.index)
        ax.set_title(title)
        fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    fig.tight_layout()
    fig.savefig(out_path, bbox_inches="tight")
    plt.close(fig)

def save_dashboard_summary(
    kpis: Dict[str, object],
    df_trend: pd.DataFrame,
    df_scored: Optional[pd.DataFrame],
    corr: Optional[pd.DataFrame],
    out_path: Path,
    title: str,
    value_col: str = "value",
):
    set_plot_style()
    fig = plt.figure(figsize=(12.5, 7.2))
    gs = fig.add_gridspec(3, 2, height_ratios=[0.9, 1.4, 1.2], hspace=0.35, wspace=0.25)

    # KPI "cards"
    ax0 = fig.add_subplot(gs[0, :])
    ax0.set_axis_off()
    ax0.set_title(title, loc="left", pad=8, fontsize=14)

    # Render KPIs as simple cards
    card_keys = ["count_points", "last_value", "mean", "max", "min", "pct_change_7"]
    display = []
    for k in card_keys:
        v = kpis.get(k, None)
        if v is None:
            display.append((k, "NA"))
        elif isinstance(v, float):
            if k == "pct_change_7":
                display.append((k, f"{v:.2f}%"))
            else:
                display.append((k, f"{v:,.3f}"))
        else:
            display.append((k, str(v)))

    # draw boxes
    n = len(display)
    for i, (k, v) in enumerate(display):
        x0 = 0.02 + i*(0.96/n)
        width = 0.96/n - 0.01
        ax0.add_patch(plt.Rectangle((x0, 0.15), width, 0.65, fill=False, linewidth=1.0))
        ax0.text(x0 + 0.01, 0.63, k.replace("_", " ").upper(), fontsize=9, va="center")
        ax0.text(x0 + 0.01, 0.35, v, fontsize=13, va="center")

    # Trend
    ax1 = fig.add_subplot(gs[1, 0])
    ax1.plot(df_trend["timestamp"], df_trend[value_col], linewidth=1.5)
    ax1.set_title("Trend")
    ax1.set_xlabel("Time")
    ax1.set_ylabel(value_col)

    # Anomalies
    ax2 = fig.add_subplot(gs[1, 1])
    if df_scored is None:
        ax2.text(0.5, 0.5, "No anomaly model run for this dataset.", ha="center", va="center")
        ax2.set_axis_off()
    else:
        ax2.plot(df_scored["timestamp"], df_scored[value_col], linewidth=1.2)
        anom = df_scored[df_scored.get("anomaly_iforest", 0) == 1]
        ax2.scatter(anom["timestamp"], anom[value_col], s=18, zorder=5, label="Anomaly")
        ax2.set_title("Anomaly markers (Isolation Forest)")
        ax2.set_xlabel("Time")
        ax2.set_ylabel(value_col)
        ax2.legend(loc="best")

    # Distribution
    ax3 = fig.add_subplot(gs[2, 0])
    ax3.hist(df_trend[value_col].dropna().astype(float).values, bins=35, alpha=0.9)
    ax3.set_title("Distribution")
    ax3.set_xlabel(value_col)
    ax3.set_ylabel("Count")

    # Correlation heatmap
    ax4 = fig.add_subplot(gs[2, 1])
    if corr is None or corr.empty:
        ax4.text(0.5, 0.5, "Correlation not available.", ha="center", va="center")
        ax4.set_axis_off()
    else:
        im = ax4.imshow(corr.values, aspect="auto")
        ax4.set_xticks(range(len(corr.columns)))
        ax4.set_yticks(range(len(corr.index)))
        ax4.set_xticklabels(corr.columns, rotation=45, ha="right")
        ax4.set_yticklabels(corr.index)
        ax4.set_title("Feature correlation (numeric)")
        fig.colorbar(im, ax=ax4, fraction=0.046, pad=0.04)

    fig.tight_layout()
    fig.savefig(out_path, bbox_inches="tight")
    plt.close(fig)
