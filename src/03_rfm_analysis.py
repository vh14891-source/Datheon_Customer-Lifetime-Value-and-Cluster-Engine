import pandas as pd

df = pd.read_csv("output/cleaned_retail_data.csv")

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

reference_date = df["InvoiceDate"].max() + pd.Timedelta(days=1)

rfm = df.groupby("CustomerID").agg({
    "InvoiceDate": lambda x: (reference_date - x.max()).days,
    "InvoiceNo": "nunique",
    "Quantity": lambda x: (x * df.loc[x.index, "UnitPrice"]).sum()
})

rfm.columns = ["Recency", "Frequency", "Monetary"]

print("RFM ANALYSIS")
print(rfm.head())

rfm.to_csv("output/rfm_data.csv")

print("\nRFM data saved successfully!")