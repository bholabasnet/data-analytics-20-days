import pandas as pd
import os

# Defining paths
raw_path = "../data/raw"
processed_path = "../data/processed"

# Loading the required datasets
orders = pd.read_csv(os.path.join(raw_path, "olist_orders_dataset.csv"))
order_items = pd.read_csv(os.path.join(raw_path, "olist_order_items_dataset.csv"))
sellers = pd.read_csv(os.path.join(raw_path, "olist_sellers_dataset.csv"))

# Filtering delivery orders only
orders = orders[orders["order_status"]=="delivered"]

# Merging orders with order_items
seller_data = order_items.merge(
    orders[["order_id", "order_purchase_timestamp"]],
    on="order_id", how="inner"
)

# Revenue per seller
seller_summary = seller_data.groupby("seller_id").agg(
    total_revenue = ("price", "sum"),
    total_orders = ("order_id", "nunique"),
    total_items = ("order_item_id", "count")   
).reset_index()

# Merging with seller state
seller_summary = seller_summary.merge(
    sellers[["seller_id", "seller_state"]],
    on="seller_id", how="left"
)

# Calculating AOV per seller
seller_summary["avg_order_value"] = (
    seller_summary["total_revenue"] / seller_summary["total_orders"]
)

# Saving CSV
seller_summary.to_csv(os.path.join(processed_path, "seller_summary.csv"), index=False)

print("Seller Summary Shape:", seller_summary.shape)
print("Total Sellers:", seller_summary["seller_id"].nunique())
print("Total Revenue:", seller_summary["total_revenue"].sum())

# Sorting seller by revenue
seller_summary = seller_summary.sort_values(
    by="total_revenue",
      ascending=False
      )

# Top 10 revenue share
top10_share = (
    seller_summary.head(10)["total_revenue"].sum() / 
    seller_summary["total_revenue"].sum()
) *100

# Top 5% revenue share
top5_percent = int(len(seller_summary) * 0.05)

top5_percent_share = (
    seller_summary.head(top5_percent)["total_revenue"].sum() / 
    seller_summary["total_revenue"].sum()
) *100

print("Top 10 Revenue Share:", top10_share)
print("Top 5% Revenue Share:", top5_percent_share)

def seller_segment(revenue):
    if revenue >= seller_summary["total_revenue"].quantile(0.95):
        return "Top Tier"
    elif revenue >= seller_summary["total_revenue"].quantile(0.75):
        return "Mid Tier"
    else:
        return "Long Tail"

seller_summary["seller_segment"] = seller_summary["total_revenue"].apply(seller_segment)

print(seller_summary["seller_segment"].value_counts())

# Seller Revenue by state
state_summary = seller_summary.groupby("seller_state").agg(
    total_revenue = ("total_revenue", "sum"),
    total_sellers = ("seller_id", "nunique")
).reset_index()

# Calculating average revenue per seller in each state
state_summary["avg_seller_revenue"] = (
state_summary["total_revenue"] / state_summary["total_sellers"]
)

# Sorting by revenue descending
state_summary = state_summary.sort_values(
     by="total_revenue",
     ascending=False
 )

# Saving 
state_summary.to_csv(os.path.join(processed_path, "seller_state_summary.csv"), index=False)

print(state_summary.head(10))

# Average revenue per seller
avg_revenue_per_seller = (
    seller_summary["total_revenue"].sum()
    / seller_summary["seller_id"].nunique()
)
print("Average Revenue per Seller:", avg_revenue_per_seller)

# Cummulative Revenue (Pareto Curve)
seller_sorted = seller_summary.sort_values(
    by="total_revenue",
    ascending=False
)
seller_sorted["cumulative_revenue"] = (
    seller_sorted["total_revenue"].cumsum()
)
seller_sorted["cumulative_revenue_percent"] = (
    seller_sorted["cumulative_revenue"] / 
    seller_sorted["total_revenue"].sum()
) *100
print(seller_sorted[seller_sorted["cumulative_revenue_percent"] <= 80].shape)
print(seller_sorted[["seller_id", "total_revenue", "cumulative_revenue", "cumulative_revenue_percent"]].head(535))

# Seller by State Performance Table
state_summary = seller_summary.groupby("seller_state").agg(
    total_revenue=("total_revenue", "sum"),
    total_sellers=("seller_id", "nunique")
).reset_index()

state_summary["avg_revenue_per_seller"] = (
    state_summary["total_revenue"] / state_summary["total_sellers"]
)

# Revenue share %
state_summary["revenue_share_percent"] = (
    state_summary["total_revenue"] 
    / seller_summary["total_revenue"].sum()
) * 100

# Sort descending
state_summary = state_summary.sort_values(
    by="total_revenue",
    ascending=False
)

print(state_summary.head(10))

# Seller perfromance by Category 
category_summary = seller_summary.groupby("top_category").agg(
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

print(category_summary.head(10))