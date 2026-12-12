import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

rfm = pd.read_csv("output/rfm_scaled.csv", index_col=0)

inertia = []

for k in range(2, 11):
    model = KMeans(n_clusters=k, random_state=42, n_init=10)
    model.fit(rfm)

    inertia.append(model.inertia_)

    print("K =", k, "Inertia =", model.inertia_)

plt.figure(figsize=(8, 5))

plt.plot(range(2, 11), inertia, marker="o")

plt.title("Elbow Method")
plt.xlabel("Number of Clusters (K)")
plt.ylabel("Inertia")

plt.savefig("output/elbow_method.png")

plt.show()

print("Elbow Method completed successfully!")