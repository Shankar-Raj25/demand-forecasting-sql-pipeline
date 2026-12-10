import duckdb

query = """
COPY (
    SELECT
        product_category,
        COUNT(*) AS total_records,
        SUM(daily_demand_units) AS total_demand_units,
        ROUND(AVG(daily_demand_units), 2) AS avg_daily_demand,
        ROUND(AVG(CASE WHEN promotional_activity = 1 THEN daily_demand_units END), 2) AS avg_promo_demand,
        ROUND(AVG(CASE WHEN promotional_activity = 0 THEN daily_demand_units END), 2) AS avg_non_promo_demand,
        ROUND(
            (AVG(CASE WHEN promotional_activity = 1 THEN daily_demand_units END)
             - AVG(CASE WHEN promotional_activity = 0 THEN daily_demand_units END))
            * 100.0
            / AVG(CASE WHEN promotional_activity = 0 THEN daily_demand_units END),
            1
        ) AS promo_lift_pct
    FROM read_parquet('data/demand_features.parquet')
    GROUP BY product_category
    ORDER BY total_demand_units DESC
) TO 'data/kpi_summary.csv' (HEADER, DELIMITER ',');
"""

con = duckdb.connect()
con.execute(query)
summary = con.execute("SELECT * FROM read_csv_auto('data/kpi_summary.csv')").df()
con.close()

print(summary.to_string(index=False))