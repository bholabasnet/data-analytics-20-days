import pandas as pd
import matplotlib.pyplot as plt

# Loading dataset
df = pd.read_csv("data/netflix_titles_cleaned.csv")

print("Dataset Shape:", df.shape)

# Visualization 1: Movies vs TV Shows

type_counts = df["type"].value_counts()

plt.figure(figsize=(6,4))
plt.bar(type_counts.index, type_counts.values)
plt.title("Movies vs TV Shows on Netflix")
plt.xlabel("Type")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("images/movies_vs_tvshows.png")
plt.show(
    
)

# Visualization 2: Top 10 Most Common Rating

rating_counts = df["rating"].value_counts().head(10)

plt.figure(figsize=(6,4))
plt.bar(rating_counts.index, rating_counts.values)
plt.xticks(rotation=45)
plt.title("Top 10 Most Common Ratings")
plt.xlabel("Rating")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("images/top_10_ratings.png")
plt.show()

 # Visualization 3: Content Growth Over Years

year_counts = df["release_year"].value_counts().sort_index()

plt.figure(figsize=(6,4))
plt.plot(year_counts.index, year_counts.values)
plt.title("Content Release Trend Over Years")
plt.xlabel("Year")
plt.ylabel("Number of Titles")
plt.tight_layout()
plt.savefig("images/content_growth.png")
plt.show()

# Visualization 4: Distribution of Content(Movie) Duration

movies = df[df["type"] == "Movie"]

plt.figure(figsize=(6,4))
plt.hist(movies["duration_value"],bins=20)
plt.title("Distribution of Movie Duration")
plt.xlabel("Duration (minutes)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("images/movie_duration_distribution.png")
plt.show()