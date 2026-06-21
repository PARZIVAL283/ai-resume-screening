import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("../outputs/experiment_results.csv")

category_scores = (
    df.groupby("Category")["Score"]
    .mean()
    .sort_values(ascending=False)
)

plt.figure(figsize=(10,6))
category_scores.plot(kind="bar")
plt.title("Average Match Score by Resume Category")
plt.xlabel("Category")
plt.ylabel("Average Score")
plt.xticks(rotation=45, ha="right")
plt.bar_label(plt.gca().containers[0], fmt="%.2f", padding=3)
plt.tight_layout()

plt.savefig("../results/category_performance.png")
plt.show()