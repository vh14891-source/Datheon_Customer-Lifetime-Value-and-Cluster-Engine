import pandas as pd

df = pd.read_excel("dataset/Online Retail.xlsx")

print("FIRST FIVE ROWS")
print(df.head())

print("\nDATASET SIZE")
print(df.shape)

print("\nCOLUMN INFORMATION")
print(df.info())

print("\nMISSING VALUES")
print(df.isnull().sum())

print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())