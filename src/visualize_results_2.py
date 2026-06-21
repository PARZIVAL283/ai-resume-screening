import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("../outputs/experiment_results.csv")

job_scores = (
    df.groupby("Job")["Score"]
    .mean()
    .sort_values(ascending=False)
)

plt.figure(figsize=(12,6))
job_scores.plot(kind="bar")
plt.title("Average Match Score by Job")
plt.xlabel("Job Title")
plt.ylabel("Average Score")
plt.xticks(rotation=45, ha="right")
plt.bar_label(plt.gca().containers[0], fmt="%.2f", padding=3)
plt.tight_layout()

plt.savefig("../results/job_performance.png")
plt.show()