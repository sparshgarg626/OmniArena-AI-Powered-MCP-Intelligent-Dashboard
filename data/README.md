# Data download instructions (do not commit large data)

This mini-project uses **two public datasets** that are relevant to dashboard monitoring + anomaly use-cases.

You can either:

1) **Auto-download small sample files (recommended for quick run)**
```bash
python -m src.download_data
```

2) **Manual download**
Place files exactly as below:

## Dataset A: Numenta Anomaly Benchmark (NAB) – NYC Taxi sample
- Download link (raw CSV): https://raw.githubusercontent.com/numenta/NAB/master/data/realKnownCause/nyc_taxi.csv
- Save as: `data/nab/nyc_taxi.csv`

Expected columns: `timestamp`, `value`

## Dataset B: Open Power System Data (OPSD) – Germany daily sample
- Download link (raw CSV): https://raw.githubusercontent.com/jenfly/opsd/master/opsd_germany_daily.csv
- Save as: `data/opsd/opsd_germany_daily.csv`

Expected columns: `Date`, `Consumption`, `Wind`, `Solar`, etc.  
This project uses `Date` and `Consumption` to demonstrate KPI + trend analytics.

## Optional dataset (not auto-downloaded): MIMIC-IV
MIMIC-IV requires PhysioNet credentialed access. If you have access, you may place your extracted CSVs under `data/mimic_iv/` and extend the loader in `src/datasets.py`.
