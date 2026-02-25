import pandas as pd
import os

# Path to raw data folder
data_path = "../data/raw"

# List all csv files
files =[f for f in os.listdir(data_path) if f.endswith(".csv")]

print("CSV Files Found:\n")
for file in files:
    print(file)

print("\n" + "="*50)

core_tables = [
    "olist_orders_dataset.csv",
    "olist_order_items_dataset.csv",
    "olist_customers_dataset.csv",
    "olist_products_dataset.csv",
    "olist_sellers_dataset.csv",
    "olist_order_payments_dataset.csv",
    "olist_order_reviews_dataset.csv",
    "product_category_name_translation.csv"
]

for file in core_tables:
    print(f"\n Loading: {file}")
    df = pd.read_csv(os.path.join(data_path, file))
    print("Shape:", df.shape)
    print("Columns:", list(df.columns))