import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

data = pd.read_csv("output/cleaned_retail_data.csv")

data["InvoiceDate"] = pd.to_datetime(data["InvoiceDate"])

data["TotalAmount"] = data["Quantity"] * data["UnitPrice"]

max_date = data["InvoiceDate"].max()
cutoff_date = max_date - pd.DateOffset(months=3)

past_data = data[data["InvoiceDate"] < cutoff_date].copy()
future_data = data[data["InvoiceDate"] >= cutoff_date].copy()

snapshot_date = cutoff_date

rfm = past_data.groupby("CustomerID").agg({
    "InvoiceDate": lambda x: (snapshot_date - x.max()).days,
    "InvoiceNo": "nunique",
    "TotalAmount": "sum"
})

rfm.columns = ["Recency", "Frequency", "Monetary"]

future_spending = future_data.groupby("CustomerID")["TotalAmount"].sum()

rfm["FutureSpending"] = future_spending
rfm["FutureSpending"] = rfm["FutureSpending"].fillna(0)

X = rfm[["Recency", "Frequency", "Monetary"]]
y = np.log1p(rfm["FutureSpending"])

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = make_pipeline(
    StandardScaler(),
    Ridge(alpha=1.0)
)

model.fit(X_train, y_train)

predictions = np.expm1(model.predict(X_test))
actual = np.expm1(y_test)

print("MAE:", mean_absolute_error(actual, predictions))
print("RMSE:", np.sqrt(mean_squared_error(actual, predictions)))
print("R2 Score:", r2_score(actual, predictions))

all_predictions = np.expm1(model.predict(X))
all_predictions = np.maximum(all_predictions, 0)

result = pd.DataFrame({
    "CustomerID": rfm.index,
    "ActualFutureSpending": rfm["FutureSpending"].values,
    "PredictedFutureSpending": all_predictions
})

result.to_csv("output/customer_clv_predictions.csv", index=False)

print("\nCLV Prediction completed!")