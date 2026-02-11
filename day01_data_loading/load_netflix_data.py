import pandas as pd

# Load dataset
file_path = "day01_data_loading/data/netflix_titles.csv"
df = pd.read_csv(file_path)

# Basic exploration
print("Dataset Shape:", df.shape)
print("\nColumns:")
print(df.columns)

print("\nFirst 5 rows:")
print(df.head())

print("\nMissing values per column:")
print(df.isnull().sum())
