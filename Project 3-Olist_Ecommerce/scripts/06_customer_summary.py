import pandas as pd
import os

# Defining paths
current_dir = os.path.dirname(os.path.abspath(__file__))
base_path = os.path.dirname(current_dir)
raw_path = os.path.join(base_path, "data", "raw")
processed_path = os.path.join(base_path, "data", "processed")

# Loading the required datasets
orders = pd.read_csv(os.path.join(raw_path, "olist_orders_dataset.csv"))
orders_revenue = pd.read_csv(os.path.join(processed_path, "orders_revenue_dataset.csv"))
customers = pd.read_csv(os.path.join(raw_path, "olist_customers_dataset.csv"))

# Filtering Delivery Orders only
orders = orders[orders["order_status"]=="delivered"]

# Converting date column
orders["order_purchase_timestamp"] = pd.to_datetime(orders["order_purchase_timestamp"])

# Merging datasets
orders = orders.merge(orders_revenue[["order_id","order_revenue"]], on="order_id", how="left")
orders = orders.merge(customers, on="customer_id", how="left")

# Aggregating per customer
customer_summary = (
    orders.groupby("customer_unique_id")
    .agg(
        total_orders = ("order_id", "count"),
        total_revenue = ("order_revenue", "sum"),
        first_order = ("order_purchase_timestamp", "min"),
        last_order = ("order_purchase_timestamp", "max")
    ).reset_index()
)

# Saving CSV
customer_summary.to_csv("../data/processed/customer_summary.csv", index=False)

#  Validating all above steps
print("Customer Summary Shape:", customer_summary.shape)
print("Average Orders per Customer:", customer_summary["total_orders"].mean())
print("Debug",customer_summary["total_orders"].value_counts().head())
repeat_customers = customer_summary[customer_summary["total_orders"]>1]
repeat_rate = len(repeat_customers)/len(customer_summary)

print("Repeat Customer Percentage:", round(repeat_rate*100,2))

# Building RMF Table
# Converting dates to datetime
customer_summary["first_order"] = pd.to_datetime(customer_summary["first_order"])
customer_summary["last_order"] = pd.to_datetime(customer_summary["last_order"])

# Checking reference date
reference_date = customer_summary["last_order"].max()

# Calculating Recency
customer_summary["recency_days"] = (
    reference_date - customer_summary["last_order"]
).dt.days

# Frequency is already calculated
customer_summary["frequency"] = customer_summary["total_orders"]

# Monetary is already calculated
customer_summary["monetary"] = customer_summary["total_revenue"]

# Building RFM Table
rfm_table = customer_summary[[
    "customer_unique_id",
    "recency_days",
    "frequency",
    "monetary"
]]

print("RFM Table Shape:", rfm_table.shape)
print(rfm_table.head())

# RFM scoring (1-5), Lower the better

rfm_table["R_score"] = pd.qcut(
    rfm_table["recency_days"],
    5,
    labels=[5,4,3,2,1]
)

rfm_table["F_score"] = pd.qcut(
    rfm_table["frequency"].rank(method="first"),
    5,
    labels=[1,2,3,4,5]
)

rfm_table["M_score"] = pd.qcut(
    rfm_table["monetary"],
    5,
    labels=[1,2,3,4,5]
)

# Converting to integer
rfm_table["R_score"] = rfm_table["R_score"].astype(int)
rfm_table["F_score"] = rfm_table["F_score"].astype(int)
rfm_table["M_score"] = rfm_table["M_score"].astype(int)

# Creating combined RFM score
rfm_table["RFM_Score"] = (
    rfm_table["R_score"].astype(str)
    + rfm_table["F_score"].astype(str)
    + rfm_table["M_score"].astype(str)
)

print("RFM Table:", rfm_table.head())

# Creating RFM Segments
def segment_customer(row):
    if row["frequency"] >= 3 and row["recency_days"] <= 60:
        return "Champion"
    elif row["frequency"] >= 2 and row["recency_days"] <= 120:
        return "Loyal Customer"
    elif row["frequency"] == 1 and row["recency_days"] <= 90:
        return "New Customer"
    elif row["recency_days"] > 180:
        return "Lost"
    else:
        return "At Risk"

rfm_table["Segment"] = rfm_table.apply(segment_customer, axis=1)
print(rfm_table["Segment"].value_counts())

# Saving RFM Table
rfm_table.to_csv("../data/processed/rfm_table.csv", index=False)