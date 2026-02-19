import pandas as pd
import matplotlib.pyplot as plt
 
file_path = "data/netflix_titles_cleaned.csv"
df = pd.read_csv(file_path)

# Splitting genres
df["genre"] = df["listed_in"].str.split(",")

# Expand into multiple rows
df_exploded = df.explode("genre")

# Removing extra spaces
df_exploded["genre"] = df_exploded["genre"].str.strip()

# Analysis 1: Top 10 Genres on Netflix
genre_counts = df_exploded["genre"].value_counts()
top10 = genre_counts.head(10)

figure = plt.figure(figsize=(10,10))
top10.plot(kind="bar")
plt.title("Top 10 Genres on Netflix")
plt.xlabel("Genre")
plt.ylabel("Number of Titles")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("images/top_genres.png")
plt.show(
    
)

# Analysis 2: Genre Composition by Content Type
genre_by_type = df_exploded.groupby(["genre", "type"]).size().unstack()

genre_by_type.plot(kind="bar", stacked=True)
plt.title("Genre Composition by Content Type")
plt.xlabel("Genre")
plt.ylabel("Number of Titles")
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig("images/genre_composition.png")
plt.show()

