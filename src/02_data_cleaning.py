import pandas as pd

df = pd.read_excel("dataset/Online Retail.xlsx")

print("Original Dataset:", df.shape)

df = df.drop_duplicates()

df = df.dropna(subset=["CustomerID"])

df = df[~df["InvoiceNo"].astype(str).str.startswith("C")]

df = df[df["Quantity"] > 0]

df = df[df["UnitPrice"] > 0]

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

df["CustomerID"] = df["CustomerID"].astype(str)

print("Cleaned Dataset:", df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

df.to_csv("output/cleaned_retail_data.csv", index=False)

print("\nCleaned data saved successfully!")