import pandas as pd

df = pd.read_csv("outputs/customer_segments.csv")

summary = df.groupby("Cluster").agg({
    "AnnualIncomeINR":"mean",
    "SpendingScore":"mean",
    "Age":"mean"
})

print(summary)