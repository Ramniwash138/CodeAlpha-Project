import pandas as pd
import numpy as np

data = {
    "OrderID": [101, 102, 103, 104, 105, 106, 107, 108],
    "Product": ["Pen", "Book", "Pen", "Bag", "Book", "Pen", "Bag", "Pen"],
    "Category": ["Stationery", "Stationery", "Stationery", "Accessories", "Stationery", "Stationery", "Accessories", "Stationery"],
    "Sales": [50, 120, 40, 500, 150, 60, 450, 55],
    "Quantity": [5, 12, 4, 2, 15, 6, 3, 5],
    "Region": ["North", "South", "East", "West", "North", "South", "East", "West"]
}

df = pd.DataFrame(data)

print("Shape:", df.shape)
print("\nFirst 5 rows:\n", df.head())
print("\nData Types:\n", df.dtypes)
print("\nMissing Values:\n", df.isnull().sum())
print("\nDuplicate Rows:", df.duplicated().sum())
print("\nSummary Statistics:\n", df.describe())

print("\nSales by Product:\n", df.groupby("Product")["Sales"].mean())
print("\nSales by Region:\n", df.groupby("Region")["Sales"].sum())
print("\nHighest Sales Row:\n", df.loc[df["Sales"].idxmax()])
print("\nLowest Sales Row:\n", df.loc[df["Sales"].idxmin()])

q1 = df["Sales"].quantile(0.25)
q3 = df["Sales"].quantile(0.75)
iqr = q3 - q1
lower = q1 - 1.5 * iqr
upper = q3 + 1.5 * iqr
outliers = df[(df["Sales"] < lower) | (df["Sales"] > upper)]
print("\nOutliers in Sales:\n", outliers)