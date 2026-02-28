import pandas as pd
import matplotlib.pyplot as plt

# Loading processed delivery analysis table
delivery_review = pd.read_csv("../data/processed/delivery_vs_review.csv")
# Removing extra spaces from columns name
delivery_review.columns = (
    delivery_review.columns.str.strip()
)
print(delivery_review.columns)

# Sorting by review score
delivery_review = delivery_review.sort_values("review_score")

# Visualization Average Delivery Days vs Review Score
plt.figure()
plt.plot(delivery_review["review_score"], delivery_review["avg_delivery_days"])
plt.xlabel("Review Score")
plt.ylabel("Average Delivery Days")
plt.title("Average Delivery Days vs Review Score")
plt.tight_layout()
plt.savefig("../images/delivery_summary.png")
plt.show(
)

# Visualization Late Delivery Percentage vs Review Score
plt.figure()
plt.plot(delivery_review["review_score"], delivery_review["late_percent"])
plt.xlabel("Review Score")
plt.ylabel("Late Delivery Percentage")
plt.title("Late Delivery Percentage vs Review Score")
plt.tight_layout()
plt.savefig("../images/late_delivery_summary.png")
plt.show()

# Calculating Correlation 
correlation = delivery_review["review_score"].corr(delivery_review["late_percent"])
print("Correlation:", correlation)
