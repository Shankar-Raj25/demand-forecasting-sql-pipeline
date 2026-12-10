# Scalable Demand Forecasting SQL Pipeline

An end-to-end retail demand forecasting and analytics pipeline built with **Python, DuckDB, SQL (CTEs & Window Functions), Parquet, and Scikit-learn**, featuring a 1M-row query engine benchmark and an executive KPI summary mart.

## Architecture
1. **Raw Layer (`data_gen.py`)**: Generates 100,000 synthetic retail demand records saved in columnar **Parquet** format.
2. **Feature Layer (`sql_features.py`)**: Uses DuckDB SQL **CTEs and Window Functions** (`LAG`, 7-day rolling `AVG`, `DENSE_RANK`) to aggregate 94,469 daily product-category records.
3. **Forecasting Model (`train_model.py`)**: Trains a leakage-free **Random Forest Regressor** using a time-aware 80/20 split.
4. **KPI Mart (`kpi_report.py`)**: Exports category-level demand and promotional lift metrics to `data/kpi_summary.csv`.

## Key Results

### Model Performance (Time-Aware Split, No Data Leakage)
* **RMSE:** 16.21
* **MAE:** 12.65
* **R² Score:** 0.9676

### Query Engine Benchmark (`benchmark.py`)
| Rows | SQLite | DuckDB | Speedup |
| :--- | :--- | :--- | :--- |
| 10,000 | 0.03s | 0.04s | 0.8x |
| 100,000 | 0.29s | 0.07s | 4.0x |
| 1,000,000 | 3.06s | 0.43s | **7.2x** |

### Business KPI Insights
* Identified a **29.4% – 31.1% promotional demand lift** across Electronics, Apparel, Furniture, and Groceries.

## How to Run
```powershell
pip install pandas duckdb pyarrow scikit-learn
python data_gen.py
python sql_features.py
python train_model.py
python benchmark.py
python kpi_report.py