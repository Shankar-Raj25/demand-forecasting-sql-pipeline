from pathlib import Path
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n_rows = 100_000

dates = pd.date_range("2024-01-01", periods=365, freq="D")
categories = ["Electronics", "Furniture", "Apparel", "Groceries"]
seasons = ["Low", "Medium", "High"]

df = pd.DataFrame({
    "order_date": rng.choice(dates, size=n_rows),
    "product_id": rng.integers(1001, 1201, size=n_rows),
    "product_category": rng.choice(categories, size=n_rows),
    "seasonality": rng.choice(seasons, size=n_rows),
    "promotional_activity": rng.choice([0, 1], size=n_rows, p=[0.7, 0.3]),
    "historical_sales": np.round(rng.uniform(20, 500, size=n_rows), 2),
})

season_boost = df["seasonality"].map({"Low": 0.85, "Medium": 1.0, "High": 1.35})
promo_boost = np.where(df["promotional_activity"] == 1, 1.25, 1.0)
df["demand_units"] = np.maximum(
    1, np.round(df["historical_sales"] * 0.45 * season_boost * promo_boost + rng.normal(0, 15, n_rows))
).astype(int)

Path("data").mkdir(exist_ok=True)
df.to_parquet("data/demand_raw.parquet", index=False)
print("Done! Total rows saved:", len(df))