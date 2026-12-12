import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

rfm = pd.read_csv("output/rfm_data.csv")

features = ["Recency", "Frequency", "Monetary"]

for feature in features:
    plt.figure(figsize=(8, 5))
    sns.histplot(rfm[feature], kde=True)
    plt.title(feature + " Distribution")
    plt.xlabel(feature)
    plt.ylabel("Number of Customers")
    plt.savefig("output/" + feature.lower() + "_distribution.png")
    plt.show()

print("RFM visualizations saved successfully!")