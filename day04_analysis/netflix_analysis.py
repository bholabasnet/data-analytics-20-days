import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

sns.set_style("whitegrid")

# Loading the dataset

df = pd.read_csv("data/netflix_titles_cleaned.csv")
print("Dataset Shape:", df.shape)

# # Analysis 1: Top 10 Content Producing Countries

# country_counts = df["country"].value_counts().head(10)

# plt.figure(figsize=(10,8))
# sns.barplot(x=country_counts.values,y=country_counts.index)
# plt.title("Top 10 Content Producing Countries")
# plt.xlabel("Number of Titles")
# plt.ylabel("Country")
# plt.savefig("images/top_countries.png")
# plt.show()

# # Analysis 2: Average Movie Duration by Year

# movies = df[df["type"]=="Movie"]

# avg_duration = movies.groupby("release_year")["duration_value"].mean()

# plt.figure(figsize=(10,8))
# plt.plot(avg_duration.index, avg_duration.values)
# plt.title("Average Movie Duration by Release Year")
# plt.xlabel("Release Year")
# plt.ylabel("Average Duration (minutes)")
# plt.savefig("images/avg_movie_duration.png")
# plt.show()

# Clearifying the data

# print("Movies shape:", movies.shape)
# print("Duration_value dtype:", movies["duration_value"].dtype)
# print("Missing duration_value:", movies["duration_value"].isnull().sum())
# print("Release year dtype:", movies["release_year"].dtype)
# print("Unique release years:", movies["release_year"].nunique())


# # Analysis 3: Rating Distribution by Content Type

# plt.figure(figsize=(10,8))
# sns.countplot(data=df, x="rating", hue="type")
# plt.xticks(rotation=45)
# plt.title("Rating Distribution by Content Type")
# plt.xlabel("Rating")
# plt.ylabel("Count")
# plt.savefig("images/rating_distribution.png")
# plt.show()

# # Analysis 4: Content Growth Over Time
# ## Extracting year from "date_added"

df["date_added"] = pd.to_datetime(df["date_added"], errors="coerce")
df["added_year"] = df["date_added"].dt.year

# ## Total Contents added per year

# content_per_year = df["added_year"].value_counts().sort_index()
# # print(content_per_year)

# ## Plotting the data

# content_per_year.plot()
# plt.xlabel("Year")
# plt.ylabel("Number of Titles Added")
# plt.title("Netflix Content Growth Over Years")
# plt.savefig("images/content_growth.png")
# plt.show()

# Analysis 4: Type-wise Content Growth

growth_by_type = df.groupby(["added_year","type"]).size().unstack()
# print(growth_by_type)

growth_by_type.plot()
plt.xlabel("Year")
plt.ylabel("Number of Titles Added")
plt.title("Netflix Content Growth Over Years")
plt.savefig("images/content_growth_by_type.png")
plt.show()