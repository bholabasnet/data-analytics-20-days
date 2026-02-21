import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
file_path = "data/students_performance.csv"
df = pd.read_csv(file_path)

# Correlation Matrix
corr = df[["math score", "reading score", "writing score"]].corr()
print("\nCorrelation Matrix:", corr)

# Visualization
plt.figure(figsize=(6,4))
sns.heatmap(corr, annot=True)
plt.title("Correlation betweeen Scores")
plt.tight_layout()
plt.savefig("images/score_correlation_matrix.png")
plt.show()



