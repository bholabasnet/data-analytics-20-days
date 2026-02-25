import pandas as pd
import os

# 1. Loading the Processed Data

data_path = "../data/processed"
orders_revenue = pd.read_csv(os.path.join(data_path, "orders_revenue_dataset.csv"))

# Converting to datetime
orders_revenue["order_purchase_timestamp"] = pd.to_datetime(orders_revenue["order_purchase_timestamp"])

# Creating Year-Month column
orders_revenue["year_month"] = orders_revenue["order_purchase_timestamp"].dt.to_period("M")

# 2. Monthly Aggregation

monthly_trend = (
    orders_revenue.groupby("year_month")
    .agg(
        total_orders = ("order_id", "count"),
        total_revenue = ("order_revenue", "sum")
    )
    .reset_index()
)

# Converting period to string for saving
monthly_trend["year_month"] = monthly_trend["year_month"].astype(str)

# 3. Revenue Growth %

monthly_trend["revenue_growth_%"] = (
    monthly_trend["total_revenue"].pct_change()*100
)
print(monthly_trend.head())

# 4. Saving

monthly_trend.to_csv(
    "../data/processed/monthly_trend.csv",
    index=False
)
print("Monthly trend saved")