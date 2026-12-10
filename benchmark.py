import sqlite3
import time
import duckdb
import numpy as np
import pandas as pd


def make_data(n_rows: int) -> pd.DataFrame:
    rng = np.random.default_rng(42)
    return pd.DataFrame({
        "order_date": rng.choice(pd.date_range("2024-01-01", periods=365, freq="D"), size=n_rows),
        "product_id": rng.integers(1001, 1201, size=n_rows),
        "demand_units": rng.integers(10, 300, size=n_rows),
    })


query = """
SELECT
    order_date,
    product_id,
    AVG(demand_units) OVER (
        PARTITION BY product_id
        ORDER BY order_date
        ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
    ) AS rolling_7d_avg
FROM demand
"""

for size in [10_000, 100_000, 1_000_000]:
    df = make_data(size)

    # 1. SQLite test
    t0 = time.perf_counter()
    con_sq = sqlite3.connect(":memory:")
    df.to_sql("demand", con_sq, index=False)
    con_sq.execute(query).fetchall()
    con_sq.close()
    t_sqlite = time.perf_counter() - t0

    # 2. DuckDB test
    t1 = time.perf_counter()
    con_dk = duckdb.connect()
    con_dk.execute(query.replace("FROM demand", "FROM df")).fetchall()
    con_dk.close()
    t_duck = time.perf_counter() - t1

    print(f"Rows: {size:>9,} | SQLite: {t_sqlite:.2f}s | DuckDB: {t_duck:.2f}s | Speedup: {t_sqlite/t_duck:.1f}x")