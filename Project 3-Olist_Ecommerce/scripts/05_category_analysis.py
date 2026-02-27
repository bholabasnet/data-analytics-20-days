import pandas as pd
import os
import matplotlib.pyplot as plt

data_path = "../data/raw"

orders = pd.read_csv(os.path.join(data_path, "olist_orders_dataset.csv"))
order_items = pd.read_csv(os.path.join(data_path, "olist_order_items_dataset.csv"))
products = pd.read_csv(os.path.join(data_path, "olist_products_dataset.csv"))

# Merging order_items with products
category_df = order_items.merge(products[['product_id','product_category_name']], on = 'product_id', how='left')

# Merging with orders
category_df = category_df.merge(orders[['order_id','order_purchase_timestamp']], on = 'order_id', how='left')

# Grouping revenue by category
revenue_by_category = (category_df.groupby('product_category_name')['price'].sum().sort_values(ascending=False))

print(revenue_by_category.head(10))

# Visualization
top10 = revenue_by_category.head(10).plot(kind="bar")
plt.title("Top 10 Categories by Revenue")
plt.ylabel("Revenue")
plt.xlabel("Category")
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig("../images/category_revenue.png")
plt.show()

# Grouping orders by category
orders_by_category = (category_df.groupby('product_category_name')['order_id'].nunique().sort_values(ascending=False))

print(orders_by_category.head(10))

# Calculating AOV by category
aov_by_category = revenue_by_category / orders_by_category
aov_by_category = aov_by_category.sort_values(ascending=False)
print(aov_by_category.head(10))

# Saving processed dataset
revenue_by_category.to_csv("../data/processed/revenue_by_category.csv")
orders_by_category.to_csv("../data/processed/orders_by_category.csv")
aov_by_category.to_csv("../data/processed/aov_by_category.csv")

# Revenue concentration in Top 10
top10_share = revenue_by_category.head(10).sum()/revenue_by_category.sum()
print(top10_share)