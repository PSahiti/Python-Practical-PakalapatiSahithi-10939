# Name: Pakalapati Sahithi
# Roll No: 10939
# Unit: 5
# Question: 5.1 - End-to-End Sales Data Cleaning & Aggregation

"""
Pandas: build a messy sales DataFrame, clean it, calculate Total_Sales,
filter with loc / iloc and summarise with groupby + agg.
"""

import numpy as np
import pandas as pd

# ---------- 1. Create data with missing values and 2 duplicate rows ----------
data = {
    "Order_ID":   [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010,
                   1011, 1012, 1013, 1014, 1015, 1005, 1010],
    "Date":       ["2026-01-05", "2026-01-12", "2026-02-03", "2026-02-18", "2026-03-07",
                   "2026-03-21", "2026-04-02", "2026-04-15", "2026-05-09", "2026-05-23",
                   "2026-06-11", "2026-06-25", "2026-07-08", "2026-07-19", "2026-08-01",
                   "2026-03-07", "2026-05-23"],
    "Region":     ["North", "South", "East", "West", "North", "South", np.nan, "West", "North",
                   "East", "South", "West", "North", "East", np.nan, "North", "East"],
    "Category":   ["Electronics", "Clothing", "Grocery", "Electronics", "Clothing", "Grocery",
                   "Electronics", "Clothing", "Grocery", np.nan, "Electronics", "Clothing",
                   "Grocery", "Electronics", "Clothing", "Clothing", np.nan],
    "Product":    ["Phone", "Jeans", "Rice", "Laptop", "Shirt", "Oil", "Tablet", "Jacket",
                   "Sugar", "Camera", "Headset", "Saree", "Flour", "Monitor", "Kurta",
                   "Shirt", "Camera"],
    "Units_Sold": [5, 12, 40, 3, 20, np.nan, 7, 9, 55, 2, 15, np.nan, 60, 4, 18, 20, 2],
    "Unit_Price": [15000, 1800, 60, 55000, 900, 150, np.nan, 3500, 45, 30000, 2500, 4000,
                   np.nan, 12000, 700, 900, 30000],
}
df = pd.DataFrame(data)

print("RAW DATA (first 5 rows):")
print(df.head())
print("\nMissing values per column:")
print(df.isnull().sum())
print("\nDuplicate rows:", df.duplicated().sum())

# ---------- 2. Cleaning ----------
df = df.drop_duplicates()                                   # remove duplicate rows
df["Date"] = pd.to_datetime(df["Date"])

for col in ["Units_Sold", "Unit_Price"]:                    # numeric: fill with median
    df[col] = df[col].fillna(df[col].median())
for col in ["Region", "Category"]:                          # text: fill with mode
    df[col] = df[col].fillna(df[col].mode()[0])

print("\nAfter cleaning: shape =", df.shape, "| missing values =", int(df.isnull().sum().sum()))

# ---------- 3. Series arithmetic ----------
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

# Data alignment demo: pandas matches values by index label, not by position
a = df["Units_Sold"].iloc[0:5]          # index labels 0-4
b = df["Unit_Price"].iloc[2:7]          # index labels 2-6
print("\nAlignment demo (labels 0,1 and 5,6 have no partner, so they become NaN):")
print(a * b)

# ---------- 4. Selection with loc and iloc ----------
df = df.set_index("Order_ID")
print("\nloc  - order 1003:\n", df.loc[1003])
print("\niloc - first 3 rows, columns 0-3:\n", df.iloc[0:3, 0:4])
print("\nloc  - Electronics orders with Total_Sales above 100000:")
print(df.loc[(df["Category"] == "Electronics") & (df["Total_Sales"] > 100000),
             ["Region", "Product", "Total_Sales"]])

# ---------- 5. Grouped summaries ----------
print("\nSales by Region:")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))

print("\nSales by Category:")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))

print("\nSummary statistics (describe):")
print(df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe())

# Save the cleaned dataset
df.to_csv("cleaned_sales.csv")
print("\nSaved cleaned_sales.csv")
