import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

rfm = pd.read_csv("output/rfm_scaled.csv", index_col=0)

scores = []

for k in range(2, 11):
    model = KMeans(n_clusters=k, random_state=42, n_init=10)
    labels = model.fit_predict(rfm)

    score = silhouette_score(rfm, labels)
    scores.append((k, score))

    print("K =", k, "Silhouette Score =", score)

best_k = max(scores, key=lambda x: x[1])[0]

print("\nBest K:", best_k)

final_model = KMeans(
    n_clusters=best_k,
    random_state=42,
    n_init=10
)

rfm["Cluster"] = final_model.fit_predict(rfm)

rfm.to_csv("output/customer_segments.csv")

print("\nCustomer clustering completed!")
print(rfm["Cluster"].value_counts())