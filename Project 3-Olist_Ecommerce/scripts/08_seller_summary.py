import pandas as pd
import os

# Defining paths

raw_path = "../data/raw"
processed_path = "../data/processed"

# Loading the required datasets
orders = pd.read_csv(os.path.join(raw_path, "olist_orders_dataset.csv"))
order_items = pd.read_csv(os.path.join(raw_path, "olist_order_items_dataset.csv"))
sellers = pd.read_csv(os.path.join(raw_path, "olist_sellers_dataset.csv"))
products = pd.read_csv(os.path.join(raw_path, "olist_products_dataset.csv"))
category_translation = pd.read_csv(
    os.path.join(raw_path, "product_category_name_translation.csv")
)

# Filtering Delivery Orders

orders = orders[orders["order_status"] == "delivered"]

# Merging order_items with orders

seller_data = order_items.merge(
    orders[["order_id", "order_purchase_timestamp"]],
    on="order_id",
    how="inner"
)

# Adding Product Category

seller_data = seller_data.merge(
    products[["product_id", "product_category_name"]],
    on="product_id",
    how="left"
)

seller_data = seller_data.merge(
    category_translation,
    on="product_category_name",
    how="left"
)

# Calculating Revenue

seller_data["revenue"] = (
    seller_data["price"] + seller_data["freight_value"]
)

# Seller Level Summary

seller_summary = seller_data.groupby("seller_id").agg(
    total_revenue=("revenue", "sum"),
    total_orders=("order_id", "nunique"),
    total_items=("order_item_id", "count")
).reset_index()

# Adding seller state
seller_summary = seller_summary.merge(
    sellers[["seller_id", "seller_state"]],
    on="seller_id",
    how="left"
)

# Calculating AOV
seller_summary["avg_order_value"] = (
    seller_summary["total_revenue"] /
    seller_summary["total_orders"]
)

# Saving seller_summary.csv

seller_summary.to_csv(
    os.path.join(processed_path, "seller_summary.csv"),
    index=False
)

# State Level Summary

state_summary = seller_summary.groupby("seller_state").agg(
    total_revenue=("total_revenue", "sum"),
    total_sellers=("seller_id", "nunique")
).reset_index()

state_summary["avg_revenue_per_seller"] = (
    state_summary["total_revenue"] /
    state_summary["total_sellers"]
)

state_summary["revenue_share_percent"] = (
    state_summary["total_revenue"] /
    seller_summary["total_revenue"].sum()
) * 100

state_summary = state_summary.sort_values(
    by="total_revenue",
    ascending=False
)

state_summary.to_csv(
    os.path.join(processed_path, "seller_state_summary.csv"),
    index=False
)

# Category Level Summary

seller_category_summary = seller_data.groupby(
    ["seller_id", "product_category_name_english"]
).agg(
    total_revenue=("revenue", "sum")
).reset_index()

category_summary = seller_category_summary.groupby(
    "product_category_name_english"
).agg(
    total_revenue=("total_revenue", "sum"),
    total_sellers=("seller_id", "nunique")
).reset_index()

category_summary["avg_revenue_per_seller"] = (
    category_summary["total_revenue"] /
    category_summary["total_sellers"]
)

category_summary = category_summary.sort_values(
    by="total_revenue",
    ascending=False
)

category_summary.to_csv(
    os.path.join(processed_path, "seller_category_summary.csv"),
    index=False
)

# Revenue Concentration Analysis

seller_sorted = seller_summary.sort_values(
    by="total_revenue",
    ascending=False
)

seller_sorted["cumulative_revenue"] = seller_sorted["total_revenue"].cumsum()

seller_sorted["cumulative_percentage"] = (
    seller_sorted["cumulative_revenue"] /
    seller_sorted["total_revenue"].sum()
) * 100

seller_sorted.to_csv(
    os.path.join(processed_path, "seller_pareto_analysis.csv"),
    index=False
)

# Printing Sumamry
print("Total Sellers:", seller_summary["seller_id"].nunique())
print("Total Revenue:", seller_summary["total_revenue"].sum())
print("Top 5 States:")
print(state_summary.head(5))
print("Top 5 Categories:")
print(category_summary.head(5))

# Seller Revenue trend over time
seller_data["order_purchase_timestamp"] = pd.to_datetime(
    seller_data["order_purchase_timestamp"]
)

seller_data["year_month"] = seller_data[
    "order_purchase_timestamp"
    ].dt.to_period("M")

monthly_seller_summary = seller_data.groupby("year_month").agg(
    total_revenue=("revenue", "sum"),
    active_sellers=("seller_id", "nunique")
).reset_index()  
  
print(monthly_seller_summary.head())
