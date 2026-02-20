import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
file_path = "data/students_performance.csv"
df = pd.read_csv(file_path)

# # Dataset Information
# print("Dataset Shape: ", df.shape)
# print("Columns:\n ", df.columns)
# print("Missing Values:\n ", df.isnull().sum())
# print("Basic Statistics:\n", df.describe())

# # Basic Distributions

# print("\nGender Distribution:")
# print(df["gender"].value_counts())

# print("\nLunch Type Distribution:")
# print(df["lunch"].value_counts())

# print("\nTest Preparation Distribution:")
# print(df["test preparation course"].value_counts())

# # Average Scores Overall

# print("\nAverage Scores of Maths:", df["math score"].mean())
# print("\nAverage Scores of Reading:", df["reading score"].mean())
# print("\nAverage Scores of Writing:", df["writing score"].mean())

# # Test Preparation Impact

# prep_group = (df.groupby("test preparation course")
# [["math score", "reading score", "writing score"]])
# print("\nAverage Scores by Test Preparation:")
# print(prep_group.mean())

# # Gender-wise Average Scores

# gender_scores = (df.groupby("gender")
# [["math score", "reading score", "writing score"]])
# print("\nAverage Scores by Gender:")
# print(gender_scores.mean())

# Lunch Type-wise Average Scores

lunch_scores = (df.groupby("lunch")
[["math score", "reading score", "writing score"]])
print("\nAverage Scores by Lunch Type:")
print(lunch_scores.mean())