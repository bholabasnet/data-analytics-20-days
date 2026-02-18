import pandas as pd
import matplotlib.pyplot as plt

file_path = "data/netflix_titles_cleaned.csv"
df = pd.read_csv(file_path)

print("Dataset Shape:", df.shape)


# Split multiple countries
df["country_split"] = df["country"].str.split(",")

# Explode into multiple rows
df_country = df.explode("country_split")

# Removing extra spaces
df_country["country_split"] = df_country["country_split"].str.strip()

# Analysis 1: Top 10 Content Producing Countries
top_countries = df_country["country_split"].value_counts().head(10)
print(top_countries)

top_countries.plot(kind="bar")
plt.title("Top 10 Netflix Content Producing Countries")
plt.xlabel("Country")
plt.ylabel("Number of Titles")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("images/top10_content_producing_countries.png")
plt.show()


# Analysis 2: Movies vs TV Shows by Country
country_type = (
    df_country
        .groupby(["country_split","type"])
        .size()
        .unstack(fill_value=0)
        .sort_values(by="Movie", ascending=False)
        .head(10)
)
print(country_type)

country_type.plot(kind="bar")
plt.title("Top 10 Netflix Content Producing Countries by Type")
plt.xlabel("Country")
plt.ylabel("Number of Titles")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("images/top10_countries_type.png")
plt.show()

