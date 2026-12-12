import pandas as pd
import matplotlib.pyplot as plt
from sklearn.decomposition import PCA
from mpl_toolkits.mplot3d import Axes3D

rfm = pd.read_csv("output/rfm_scaled.csv", index_col=0)

segments = pd.read_csv("output/customer_segments.csv", index_col=0)

pca = PCA(n_components=3)

pca_result = pca.fit_transform(rfm)

pca_df = pd.DataFrame(
    pca_result,
    columns=["PC1", "PC2", "PC3"],
    index=rfm.index
)

pca_df["Cluster"] = segments["Cluster"]

fig = plt.figure(figsize=(10, 7))

ax = fig.add_subplot(111, projection="3d")

for cluster in sorted(pca_df["Cluster"].unique()):
    data = pca_df[pca_df["Cluster"] == cluster]

    ax.scatter(
        data["PC1"],
        data["PC2"],
        data["PC3"],
        label=f"Cluster {cluster}"
    )

ax.set_title("Customer Segmentation - 3D PCA")
ax.set_xlabel("PC1")
ax.set_ylabel("PC2")
ax.set_zlabel("PC3")

ax.legend()

plt.savefig("output/pca_3d_visualization.png")

plt.show()

print("PCA visualization completed!")