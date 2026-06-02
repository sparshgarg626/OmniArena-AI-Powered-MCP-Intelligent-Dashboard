# OmniArena Mini-Project Summary (opsd)

**Dataset:** Open Power System Data (OPSD) - Germany Daily (sample)

## 1) Dataset loading + inspection

- Shape: {'rows': 4383, 'cols': 2}
- Columns: ['timestamp', 'value']
- Missing values: {'timestamp': 0, 'value': 0}

## 2) Preprocessing + feature engineering

- coerce_numeric: Converted value column to numeric with coercion (non-numeric -> NaN).
- resample: Resampled to frequency=D using mean aggregation.
- missing_fill: Filled missing values using time interpolation, then ffill/bfill for edges.
- missing_counts: Missing before fill: 0; after fill: 0.
- features: Created calendar, lag (1/7), rolling mean/std (7) features; dropped rows with NaN lags.

## 3) Baseline analytics for dashboard

### KPI snapshot
- count_points: 4383
- mean: 1338.6758355897787
- median: 1367.1230000000005
- std: 165.7567979410516
- min: 842.395
- max: 1709.5679999999998
- last_value: 1107.11488
- delta_7: -34.642419999999674
- pct_change_7: -3.0341316845505903

### Value distribution (quantiles)
- p01: 955.3410
- p05: 1038.8926
- p25: 1217.8590
- p50: 1367.1230
- p75: 1457.7610
- p95: 1577.3128
- p99: 1632.1843

## 4) ML component: anomaly detection (Isolation Forest)

- n_anomalies: 44
- contamination: 0.01
- n_estimators: 200
- random_state: 42

## 5) Generated outputs

- opsd_trend.png
- opsd_distribution.png
- opsd_anomalies.png
- opsd_correlation.png
- opsd_dashboard_summary.png
