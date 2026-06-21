import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("../outputs/experiment_results.csv")

heatmap_data = pd.pivot_table(
    df,
    values="Score",
    index="Category",
    columns="Job",
    aggfunc="mean"
)

plt.figure(figsize=(14,8))

sns.heatmap(
    heatmap_data,
    annot=False,
    cmap="YlGnBu"
)

plt.title("Average Match Score: Job vs Category")

plt.tight_layout()

plt.savefig("../results/job_category_heatmap.png")
plt.show()