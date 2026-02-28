import pandas as pd
import os

# Defining paths
current_dir = os.path.dirname(os.path.abspath(__file__))
base_path = os.path.dirname(current_dir)
raw_path = os.path.join(base_path, "data", "raw")
processed_path = os.path.join(base_path, "data", "processed")

# Loading the required datasets
orders = pd.read_csv(os.path.join(raw_path, "olist_orders_dataset.csv"))
customers = pd.read_csv(os.path.join(raw_path, "olist_customers_dataset.csv"))
reviews = pd.read_csv(os.path.join(raw_path, "olist_order_reviews_dataset.csv"))

print("Orders Shape:", orders.shape)
print("Customers Shape:", customers.shape)
print("Reviews Shape:", reviews.shape)

# Converting Date Columns

date_columns = [
    "order_purchase_timestamp",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]
for col in date_columns:
    orders[col] = pd.to_datetime(orders[col])

# Filtering Delivery Orders only
delivered_orders = orders[orders["order_status"]=="delivered"].copy()
print("Delivered Orders Shape:", delivered_orders.shape)

# Calculating Delivery Matrices
## Actual delivery time
delivered_orders["delivery_days"]=(
    delivered_orders["order_delivered_customer_date"] -
      delivered_orders["order_purchase_timestamp"]
).dt.days

## Delay time (positive=late, negative=early)
delivered_orders["delay_days"] = (
    delivered_orders["order_delivered_customer_date"] -
      delivered_orders["order_estimated_delivery_date"]
).dt.days

# Calculating overall KPIs
avg_delivery = delivered_orders["delivery_days"].mean()
median_delivery = delivered_orders["delivery_days"].median()

print("Average Delivery Days:", round(avg_delivery, 2))
print("Median Delivery Days:", median_delivery)

late_percent = (delivered_orders["delay_days"] > 0).mean() * 100
early_percent = (delivered_orders["delay_days"] < 0).mean() * 100

print("Late Delivery Percentage:", round(late_percent, 2))
print("Early Delivery Percentage:", round(early_percent, 2))

# Saving Delivery Summary

delivered_summary = pd.DataFrame({
    "avg_delivery_days": [avg_delivery],
    "median_delivery_days": [median_delivery],
    "late_delivery_percent": [late_percent],
    "early_delivery_percent": [early_percent]
})

delivered_summary.to_csv(os.path.join(processed_path, "delivery_summary.csv"), index=False)

# Analyzing Delivery by State
## Merging
delivery_state = delivered_orders.merge(
    customers,
    on = "customer_id",
    how = "left"
)
## Grouping
delivery_by_state = delivery_state.groupby("customer_state").agg(
    avg_delivery_days = ("delivery_days","mean"),
    late_percent = ("delay_days", lambda x: (x > 0).mean() * 100),
    total_orders = ("order_id", "count")
).reset_index()

## Saving
delivery_by_state.to_csv(os.path.join(processed_path, "delivery_by_state.csv"), index=False)
print(delivery_by_state.head())

# Analyzing Delivery vs Review Score
delivery_review = delivered_orders.merge(
    reviews,
    on="order_id",
    how="left"
)
review_analysis = delivery_review.groupby("review_score").agg(
    avg_delivery_days = ("delivery_days","mean"),
    late_percent = ("delay_days", lambda x: (x > 0).mean() * 100),
    total_orders = ("order_id", "count")
).reset_index()

#Saving CSV
review_analysis.to_csv(os.path.join(processed_path, "delivery_vs_review.csv"), index=False)
print(review_analysis)


