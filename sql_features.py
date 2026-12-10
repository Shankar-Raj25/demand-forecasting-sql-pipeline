import time
import duckdb

start = time.perf_counter()

query = """
COPY (
    WITH daily_product AS (
        SELECT
            CAST(order_date AS DATE) AS order_date,
            product_id,
            product_category,
            seasonality,
            MAX(promotional_activity) AS promotional_activity,
            SUM(historical_sales) AS daily_historical_sales,
            SUM(demand_units) AS daily_demand_units
        FROM read_parquet('data/demand_raw.parquet')
        WHERE demand_units >= 0
        GROUP BY 1, 2, 3, 4
    )
    SELECT
        *,
        LAG(daily_demand_units, 1) OVER (
            PARTITION BY product_id
            ORDER BY order_date
        ) AS prev_day_demand,
        ROUND(AVG(daily_demand_units) OVER (
            PARTITION BY product_id
            ORDER BY order_date
            ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
        ), 2) AS rolling_7d_avg_demand,
        DENSE_RANK() OVER (
            PARTITION BY product_category
            ORDER BY daily_demand_units DESC
        ) AS category_demand_rank
    FROM daily_product
) TO 'data/demand_features.parquet' (FORMAT PARQUET);
"""

con = duckdb.connect()
con.execute(query)
preview = con.execute("SELECT COUNT(*) AS total_rows FROM read_parquet('data/demand_features.parquet')").fetchone()
elapsed = time.perf_counter() - start
con.close()

print(f"SQL Features ready in {elapsed:.2f}s! Total rows: {preview[0]}")