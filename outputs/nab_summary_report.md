# OmniArena Mini-Project Summary (nab)

**Dataset:** Numenta Anomaly Benchmark (NAB) - NYC Taxi (sample)

## 1) Dataset loading + inspection

- Shape: {'rows': 10320, 'cols': 2}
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
- count_points: 215
- mean: 15137.569379844963
- median: 15299.9375
- std: 1932.8802080811672
- min: 4834.541666666667
- max: 20553.5
- last_value: 18702.479166666668
- delta_7: 2067.104166666668
- pct_change_7: 12.425954730004845

### Value distribution (quantiles)
- p01: 8251.5417
- p05: 11998.1812
- p25: 14205.1979
- p50: 15299.9375
- p75: 16209.4271
- p95: 18321.6167
- p99: 18768.8025

## 4) ML component: anomaly detection (Isolation Forest)

- n_anomalies: 3
- contamination: 0.01
- n_estimators: 200
- random_state: 42

## 5) Generated outputs

- nab_trend.png
- nab_distribution.png
- nab_anomalies.png
- nab_correlation.png
- nab_dashboard_summary.png
