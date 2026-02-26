import pandas as pd
import os 

# 1. Loading the data

data_path = "../data/raw"

orders = pd.read_csv(os.path.join(data_path, "olist_orders_dataset.csv"))
order_items = pd.read_csv(os.path.join(data_path, "olist_order_items_dataset.csv"))

# 2. Revenue Per Order
# Sum price per order
revenue_per_order = (order_items.groupby("order_id")["price"].sum().reset_index())

revenue_per_order.rename(columns={"price":"order_revenue"},inplace=True)
print("Revenue table shape:", revenue_per_order.shape)

# 3. Merge with orders

orders_revenue = orders.merge(revenue_per_order,on="order_id", how="left")

print("Merged table shape:",orders_revenue.shape)

# 4. Basic KPIs

total_revenue = orders_revenue["order_revenue"].sum()
total_orders = orders_revenue["order_id"].nunique()
avg_order_value = total_revenue / total_orders

print("\n --------KPI SUMMARY--------")
print("Total Revenue:", total_revenue)
print("Total Orders:", total_orders)
print("Average Order Value:", avg_order_value)

# 5.Saving the Clean Dataset

clean_path = "../data/processed"

if not os.path.exists(clean_path):
    os.makedirs(clean_path)

orders_revenue.to_csv(os.path.join(clean_path, "orders_revenue_dataset.csv"), index=False)

print("\n File saved successfully!")

