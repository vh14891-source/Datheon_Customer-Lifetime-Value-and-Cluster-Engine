import pandas as pd

rfm = pd.read_csv("output/rfm_data.csv", index_col=0)

segments = pd.read_csv("output/customer_segments.csv", index_col=0)

rfm["Cluster"] = segments["Cluster"]

profile = rfm.groupby("Cluster").agg({
    "Recency": "mean",
    "Frequency": "mean",
    "Monetary": "mean"
})

print("\nCustomer Segment Profile:")
print(profile.round(2))

profile.to_csv("output/customer_profile.csv")

print("\nCustomer profiling completed!")