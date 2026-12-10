from pathlib import Path
import pandas as pd


def test_raw_data_valid():
    path = Path("data/demand_raw.parquet")
    assert path.exists(), "demand_raw.parquet missing hai"
    df = pd.read_parquet(path)
    assert len(df) == 100_000
    assert (df["demand_units"] >= 0).all()


def test_silver_features_columns():
    path = Path("data/demand_features.parquet")
    assert path.exists(), "demand_features.parquet missing hai"
    df = pd.read_parquet(path)
    expected_cols = {
        "order_date",
        "product_id",
        "product_category",
        "prev_day_demand",
        "rolling_7d_avg_demand",
        "category_demand_rank",
    }
    assert expected_cols.issubset(df.columns)
    assert (df["daily_demand_units"] >= 0).all()


def test_kpi_summary_valid():
    path = Path("data/kpi_summary.csv")
    assert path.exists(), "kpi_summary.csv missing hai"
    df = pd.read_csv(path)
    assert len(df) == 4
    assert (df["promo_lift_pct"] > 0).all()