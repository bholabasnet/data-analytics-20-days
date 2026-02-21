import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
file_path = "data/students_performance.csv"
df = pd.read_csv(file_path)

# Dataset Information
print("Dataset Shape: ", df.shape)
print("Columns:\n ", df.columns)
print("Missing Values:\n ", df.isnull().sum())
print("Basic Statistics:\n", df.describe())

# Basic Distributions

print("\nGender Distribution:")
print(df["gender"].value_counts())

print("\nLunch Type Distribution:")
print(df["lunch"].value_counts())

print("\nTest Preparation Distribution:")
print(df["test preparation course"].value_counts())

# Average Scores

print("\nAverage Scores of Maths:", df["math score"].mean())
print("\nAverage Scores of Reading:", df["reading score"].mean())
print("\nAverage Scores of Writing:", df["writing score"].mean())

# Average Score Overall by Gender, Lunch Type and Test Preparation
df["average_score"] = df[["math score", "reading score", "writing score"]].mean(axis=1)
print("Overall Average Score:", df["average_score"].mean())

print(df.groupby("gender")["average_score"].mean())
print(df.groupby("lunch")["average_score"].mean())
print(df.groupby("test preparation course")["average_score"].mean())

# Test Preparation Impact

prep_group = (df.groupby("test preparation course")
[["math score", "reading score", "writing score"]])
print("\nAverage Scores by Test Preparation:")
print(prep_group.mean())

# Visualization
prep_group.mean().plot(kind="bar")
plt.title("Average Scores by Test Preparation")
plt.xlabel("Test Preparation")
plt.ylabel("Average Scores")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("images/test_prep_impact.png")
plt.show()


# Gender-wise Average Scores

gender_scores = (df.groupby("gender")
[["math score", "reading score", "writing score"]]).mean()
print("\nAverage Scores by Gender:")
print(gender_scores)

# Visualization
gender_scores.mean().plot(kind="bar")
plt.title("Average Scores by Gender")
plt.xlabel("Gender")
plt.ylabel("Average Scores")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("images/gender_average_scores.png")
plt.show()

# Gender-wise Distribution of Average Scores

df["average_score"] = df[["math score", "reading score", "writing score"]].mean(axis=1)
plt.figure(figsize=(6,4))
sns.boxplot(x="gender", y="average_score", data=df)
plt.title("Score Distribution by Gender")
plt.tight_layout()
plt.savefig("images/gender_boxplot.png")
plt.show()

# Lunch Type-wise Average Scores

lunch_scores = (df.groupby("lunch")
[["math score", "reading score", "writing score"]])
print("\nAverage Scores by Lunch Type:")
print(lunch_scores.mean())

# Visualization
lunch_scores.mean().plot(kind="bar")
plt.title("Average Scores by Lunch Type")
plt.ylabel("Average Scores")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("images/lunch_vs_average_scores.png")
plt.show(
    
)