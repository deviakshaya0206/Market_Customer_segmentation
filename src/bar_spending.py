import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("outputs/customer_segments.csv")

cluster_spending = df.groupby("Cluster")["SpendingScore"].mean()

plt.figure(figsize=(6,4))
plt.bar(cluster_spending.index, cluster_spending.values)

plt.title("Average Spending Score per Cluster")
plt.xlabel("Cluster")
plt.ylabel("Spending Score")

plt.savefig("static/bar_spending.png")
plt.show()