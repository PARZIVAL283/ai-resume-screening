import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("../outputs/experiment_results.csv")

plt.figure(figsize=(10,6))

plt.hist(
    df["Score"],
    bins=20
)

plt.title("Distribution of Match Scores")
plt.xlabel("Match Score")
plt.ylabel("Frequency")
plt.bar_label(plt.gca().containers[0], fmt="%.2f", padding=3)
plt.tight_layout()

plt.savefig("../results/score_distribution.png")
plt.show()