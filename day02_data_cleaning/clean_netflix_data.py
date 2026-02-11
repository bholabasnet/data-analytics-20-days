import pandas as pd

#Load dataset
file_path = "data/netflix_titles.csv"
df = pd.read_csv(file_path)

print("Initial shape:", df.shape)

# 1. Finding missing values
missing = df.isnull().sum()
print("\n Missing values per column:\n", missing)

# 2. Checking for duplicates values
duplicates = df.duplicated().sum()
print("\n Number of duplicate rows:", duplicates)

# 3. Filling missing text fields with unknown
text_columns = ["director", "cast", "country"]

for col in text_columns:
    df[col] = df[col].fillna("Unknown")

# 4. Drop rows with missing date_added
df = df.dropna(subset=["date_added"])   

# 5. Dropping duplicate entries
df = df.drop_duplicates()
print("\nShape after removing duplicates:", df.shape)

# 6. Standardize type column and country column
df["type"] = df["type"].str.strip().str.title()
df["country"] = df["country"].str.strip()

# 7. Handling rating columns
df["rating"] = df["rating"].fillna("Unknown")

print("\nUnique values in rating:")
print(df["rating"].value_counts())

# 8. Handling duration column
df = df.dropna(subset=["duration"])

duration_split = df["duration"].str.split(" ", expand=True)

df["duration_value"] = duration_split[0].astype("Int64")
df["duration_unit"] = duration_split[1]

print("\nSample duration values:")
print(df[["duration", "duration_value", "duration_unit"]].head())

# 9. Final check
print("\nFinal shape:", df.shape)
print("\nRemaining missing values:\n", df.isnull().sum())

# 10. Saving cleaned data
df.to_csv("data/netflix_titles_cleaned.csv", index=False)
print("\n Cleaned dataset saved.")