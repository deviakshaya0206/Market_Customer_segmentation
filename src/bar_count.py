import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("outputs/customer_segments.csv")

cluster_count = df["Cluster"].value_counts().sort_index()

plt.figure(figsize=(6,4))
plt.bar(cluster_count.index, cluster_count.values)

plt.title("Number of Customers per Cluster")
plt.xlabel("Cluster")
plt.ylabel("Count")

plt.savefig("static/bar_cluster_count.png")
plt.show()