import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans

df = pd.read_csv("data/customers.csv")

X = df[['AnnualIncomeINR', 'SpendingScore']]

# Scale data
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# KMeans
kmeans = KMeans(n_clusters=4, random_state=42)
clusters = kmeans.fit_predict(X_scaled)

# PCA for 2D visualization
pca = PCA(n_components=2)
pca_result = pca.fit_transform(X_scaled)

plt.figure(figsize=(8,6))
plt.scatter(
    pca_result[:,0],
    pca_result[:,1],
    c=clusters,
    s=100,
    alpha=0.7
)

plt.title("Customer Segmentation (K-Means Clusters)")
plt.xlabel("PCA 1")
plt.ylabel("PCA 2")

plt.savefig("static/clustering_scatter.png")
plt.show()