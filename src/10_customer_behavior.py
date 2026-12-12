import pandas as pd

data = pd.read_csv("output/cleaned_retail_data.csv")

data["InvoiceDate"] = pd.to_datetime(data["InvoiceDate"])

data["TotalAmount"] = data["Quantity"] * data["UnitPrice"]

customer_behavior = data.groupby("CustomerID").agg({
    "InvoiceNo": "nunique",
    "Quantity": "sum",
    "TotalAmount": "sum"
})

customer_behavior.columns = [
    "OrderFrequency",
    "TotalQuantity",
    "TotalSpending"
]

segments = pd.read_csv("output/customer_segments.csv", index_col=0)

customer_behavior["Cluster"] = segments["Cluster"]

profile = customer_behavior.groupby("Cluster").agg({
    "OrderFrequency": "mean",
    "TotalQuantity": "mean",
    "TotalSpending": "mean"
})

print("\nCustomer Behaviour Analysis:")
print(profile.round(2))

profile.to_csv("output/customer_behavior.csv")

print("\nCustomer behaviour analysis completed!")