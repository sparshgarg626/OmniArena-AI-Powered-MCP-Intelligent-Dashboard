# OmniArena: AI-Powered MCP Intelligent Dashboard — Reproducible Mini-Project

This repository is a **small, reproducible** codebase that produces verifiable outputs (PNGs + markdown reports) supporting typical Weekly Progress Report (WPR) claims for the research topic:

> **OmniArena: AI-Powered MCP Intelligent Dashboard**

## What this project demonstrates (mapped to WPR)
It generates real outputs showing:

- **Dataset loading + inspection**
  - schema (columns + dtypes), missing values, summary stats
- **Preprocessing**
  - null handling, type cleanup, time-based resampling/aggregation
  - basic feature engineering (calendar features, lags, rolling stats)
- **Baseline analytics for a dashboard**
  - trends, KPI values (“cards”), distribution summaries, correlation/feature summary
- **ML component for dashboard intelligence**
  - **Anomaly detection using Isolation Forest** (baseline)

These directly align with your WPR claims about dataset finalization/inspection, preprocessing understanding, and baseline dashboard-style analytics + an intelligence component. (See the final section: **How this evidence supports WPR claims**.)

---

## Datasets used (public + credible)

### 1) Numenta Anomaly Benchmark (NAB)
- **Official URL:** https://github.com/numenta/NAB
- **DOI (paper):** https://doi.org/10.1016/j.neucom.2017.04.070
- **Why it fits dashboards:** streaming/telemetry-style time series designed for anomaly detection evaluation.

### 2) Open Power System Data (OPSD)
- **Official URL:** https://open-power-system-data.org/
- **DOI (paper describing dataset):** https://doi.org/10.1016/j.apenergy.2018.11.097
- **Why it fits dashboards:** operational KPIs (consumption + generation) that naturally support trend and monitoring dashboards.

> **Note:** Your WPR also mentions MIMIC-IV. This repo includes an *optional* placeholder entry for MIMIC-IV because the dataset requires PhysioNet credentialed access.

---

## Project structure

```
omniarena_mini_project/
  src/
    download_data.py
    datasets.py
    preprocess.py
    analytics.py
    model_anomaly.py
    viz.py
    run_pipeline.py
  data/
    README.md
  outputs/
    (generated PNGs + markdown reports)
  requirements.txt
  README.md
```

---

## Environment setup

### Option A: Google Colab (recommended)
In Colab:

```bash
!git clone <your_repo_or_local_upload>
%cd omniarena_mini_project
!pip install -r requirements.txt
!python -m src.download_data
!python -m src.run_pipeline --dataset all
```

### Option B: Local (Python 3.10+)
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Mac/Linux: source .venv/bin/activate
pip install -r requirements.txt

python -m src.download_data
python -m src.run_pipeline --dataset all
```

---

## How to run

### Run both datasets (if downloaded)
```bash
python -m src.run_pipeline --dataset all
```

### Run a single dataset
```bash
python -m src.run_pipeline --dataset nab
python -m src.run_pipeline --dataset opsd
```

### Fallback mode
If you only downloaded one dataset, the pipeline will **skip** the missing one and still finish successfully.

---

## Outputs produced (verifiable)

For each dataset processed, the pipeline writes:

- `outputs/<dataset>_trend.png` — time-series trend
- `outputs/<dataset>_distribution.png` — histogram distribution
- `outputs/<dataset>_anomalies.png` — anomaly markers over trend
- `outputs/<dataset>_correlation.png` — feature correlation heatmap
- `outputs/<dataset>_dashboard_summary.png` — multi-panel dashboard-style image
- `outputs/<dataset>_summary_report.md` — dataset inspection + preprocessing notes + KPIs + anomaly stats

Additionally:
- `outputs/summary_report.md` — combined summary across datasets

---

## How this evidence supports WPR claims (bullet points)

- **“Shortlisted/finalized datasets relevant to intelligent dashboards”**
  - This repo is dataset-driven and uses **two public benchmark datasets** used in monitoring-style dashboards (NAB + OPSD).
- **“Understood dataset structure + preprocessing approach”**
  - `outputs/<dataset>_summary_report.md` includes schema, missing-value counts, and preprocessing notes (resampling + fill strategy + feature engineering).
- **“Prepared baseline analytics and visualizations”**
  - The generated PNGs show trends, distributions, KPI cards, and correlation summaries appropriate for a dashboard UI.
- **“ML component suitable for dashboard intelligence”**
  - The anomaly plot and report show a working **Isolation Forest** baseline with detected anomaly counts and parameters.

---

## Reproducibility notes

- Runtime is intended to be < 5 minutes on a typical laptop / Colab CPU.
- The project avoids downloading huge data by default; it uses small representative CSV samples.
