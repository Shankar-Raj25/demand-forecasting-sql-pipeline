import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, root_mean_squared_error, r2_score

df = pd.read_parquet("data/demand_features.parquet").dropna().sort_values("order_date")

df_encoded = pd.get_dummies(df, columns=["product_category", "seasonality"], drop_first=True)
#feature_cols = [c for c in df_encoded.columns if c not in ["order_date", "product_id", "daily_demand_units"]]
feature_cols = [
    c for c in df_encoded.columns
    if c not in [
        "order_date",
        "product_id",
        "daily_demand_units",
        "category_demand_rank",
        "rolling_7d_avg_demand",
    ]
]

# Time-aware split: before 80% dates train, after 20% dates test
split_idx = int(len(df_encoded) * 0.8)
train_df = df_encoded.iloc[:split_idx]
test_df = df_encoded.iloc[split_idx:]

X_train, y_train = train_df[feature_cols], train_df["daily_demand_units"]
X_test, y_test = test_df[feature_cols], test_df["daily_demand_units"]

model = RandomForestRegressor(n_estimators=100, max_depth=12, random_state=42, n_jobs=-1)
model.fit(X_train, y_train)
preds = model.predict(X_test)

rmse = root_mean_squared_error(y_test, preds)
mae = mean_absolute_error(y_test, preds)
r2 = r2_score(y_test, preds)

print(f"RMSE: {rmse:.2f} | MAE: {mae:.2f} | R2: {r2:.4f}")

# Top 3 important features
imp = pd.Series(model.feature_importances_, index=feature_cols).sort_values(ascending=False)
print("\nTop 3 Drivers:\n", imp.head(3).round(4))
