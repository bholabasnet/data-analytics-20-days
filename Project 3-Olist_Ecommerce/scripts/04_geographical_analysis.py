import pandas as pd
import os
import matplotlib.pyplot as plt


data_path = "../data/raw"

# Loading the datasets
orders = pd.read_csv(os.path.join(data_path, "olist_orders_dataset.csv"))
order_items = pd.read_csv(os.path.join(data_path, "olist_order_items_dataset.csv"))
customers = pd.read_csv(os.path.join(data_path, "olist_customers_dataset.csv"))

# Analysis 1: Top 10 Revenue Generating States
# Merging orders with orders_items
df = pd.merge(orders, order_items, on="order_id")

# Merging with customers 
df = pd.merge(df, customers, on="customer_id")

# Revenue column
df["revenue"] = df["price"] + df["freight_value"]

# Grouping by state
state_revenue = df.groupby("customer_state")["revenue"].sum().sort_values(ascending=False)

print("Top 10 Revenue Generating States:")
print(state_revenue.head(10))

# Visualization
top10_states = state_revenue.head(10).plot(kind="bar")
plt.title("Top 10 Revenue by State")
plt.xlabel("State")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("../images/state_revenue.png")
plt.show()

# Convert to DataFrame
state_revenue_df = state_revenue.reset_index()
state_revenue_df.columns = ["customer_state", "total_revenue"]

# Saving CSV
state_revenue_df.to_csv("../data/processed/state_revenue.csv", index=False)


# Analysis 2: Orders per State
# Grouping by state
state_orders = df.groupby("customer_state")["order_id"].nunique().sort_values(ascending=False)

state_orders_df = state_orders.reset_index()
state_orders_df.columns = ["customer_state", "total_orders"]

# Saving CSV
state_orders_df.to_csv("../data/processed/orders_by_state.csv", index=False)   

# Visualization
top_orders = state_orders.sort_values(ascending=False).head(10).plot(kind="bar")
plt.title("Top 10 States by Orders")
plt.ylabel("Total Orders")
plt.xlabel("State")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("../images/state_orders.png")
plt.show()

# Analysis 3: Average Order Value per State

state_aov = state_revenue / state_orders

state_aov_df = state_aov.reset_index()
state_aov_df.columns = ["customer_state", "average_order_value"]

# Saving CSV
state_aov_df.to_csv("../data/processed/aov_by_state.csv", index=False)

# Visualization
top_aov = state_aov.sort_values(ascending=False).head(10)
top_aov.plot(kind="bar")
plt.title("Top 10 States by Average Order Value")
plt.ylabel("Average Order Value")
plt.xlabel("State")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("../images/state_aov.png")
plt.show()
