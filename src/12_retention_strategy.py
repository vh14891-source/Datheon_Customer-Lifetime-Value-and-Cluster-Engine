import pandas as pd

rfm = pd.read_csv("output/rfm_data.csv", index_col=0)

segments = pd.read_csv("output/customer_segments.csv", index_col=0)

rfm["Cluster"] = segments["Cluster"]

profile = rfm.groupby("Cluster").agg({
    "Recency": "mean",
    "Frequency": "mean",
    "Monetary": "mean"
})

champion_cluster = profile[
    (profile["Recency"] == profile["Recency"].min())
].index[0]

at_risk_cluster = profile[
    (profile["Recency"] == profile["Recency"].max())
].index[0]

loyal_cluster = profile["Frequency"].idxmax()

low_value_cluster = profile["Monetary"].idxmin()

strategies = {}

for cluster in profile.index:

    if cluster == champion_cluster:
        strategies[cluster] = "Loyalty Rewards"

    elif cluster == at_risk_cluster:
        strategies[cluster] = "Re-engagement Offers"

    elif cluster == loyal_cluster:
        strategies[cluster] = "Membership Offers"

    elif cluster == low_value_cluster:
        strategies[cluster] = "Discount Campaigns"

    else:
        strategies[cluster] = "Personalized Recommendations"

rfm["MarketingStrategy"] = rfm["Cluster"].map(strategies)

rfm.to_csv("output/retention_recommendations.csv")

print("Customer Retention Strategy:")
print(rfm[["Cluster", "MarketingStrategy"]].head(10))

print("\nRetention strategy completed!")