import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler

rfm = pd.read_csv("output/rfm_data.csv", index_col=0)

features = ["Recency", "Frequency", "Monetary"]

rfm_log = np.log1p(rfm[features])

scaler = StandardScaler()

rfm_scaled = scaler.fit_transform(rfm_log)

rfm_scaled = pd.DataFrame(
    rfm_scaled,
    columns=features,
    index=rfm.index
)

rfm_scaled.to_csv("output/rfm_scaled.csv")

print("TRANSFORMED RFM DATA")
print(rfm_scaled.head())

print("\nFinal dataset shape:", rfm_scaled.shape)

print("\nRFM transformation completed successfully!")