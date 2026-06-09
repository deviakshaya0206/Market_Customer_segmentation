import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("outputs/customer_segments.csv")

cluster_income = df.groupby("Cluster")["AnnualIncomeINR"].mean()

plt.figure(figsize=(6,4))
plt.bar(cluster_income.index, cluster_income.values)

plt.title("Average Income per Cluster")
plt.xlabel("Cluster")
plt.ylabel("Income (INR)")

plt.savefig("static/bar_income.png")
plt.show()