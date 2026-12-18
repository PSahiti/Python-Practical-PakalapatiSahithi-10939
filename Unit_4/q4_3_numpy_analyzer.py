# Name: Pakalapati Sahithi
# Roll No: 10939
# Unit: 4
# Question: 4.3 - NumPy Numerical Sales Matrix Analyzer

"""
30 days of sales for 4 stores using NumPy: creation, reshaping, slicing,
statistics, boolean indexing, broadcasting and median replacement.
"""

import numpy as np

np.random.seed(42)          # same random numbers every run

STORES = ["Store A", "Store B", "Store C", "Store D"]

# 1. Create a 1D array of 120 random daily sales values (20 to 99)
sales_1d = np.random.randint(20, 100, size=120).astype(float)

# Insert a few invalid values (-1 means a faulty reading) to clean later
sales_1d[[5, 37, 80, 101]] = -1

# 2. Reshape into (30 days, 4 stores)
sales = sales_1d.reshape(30, 4)
print("Matrix shape:", sales.shape)
print("First 5 days:\n", sales[:5])

# 3. Replace invalid values with the median of the valid values in that column
masked = np.ma.masked_less(sales, 0)                  # hide the invalid values
column_medians = np.ma.median(masked, axis=0).data    # median of valid values only
invalid_count = int((sales < 0).sum())
sales = np.where(sales < 0, column_medians, sales)
print(f"\nReplaced {invalid_count} invalid values with column medians: {column_medians}")

# 4. Weekly (block) view: 3 blocks of 10 days x 4 stores
weekly = sales.reshape(3, 10, 4)
print("Weekly view shape:", weekly.shape)

# 5. Row-wise and column-wise statistics
print("\n--- Column-wise (per store) ---")
print("Sum :", sales.sum(axis=0))
print("Mean:", sales.mean(axis=0).round(2))
print("Std :", sales.std(axis=0).round(2))
print("Best day for each store (day number):", sales.argmax(axis=0) + 1)

print("\n--- Row-wise (per day) ---")
daily_total = sales.sum(axis=1)
print("Best day overall: Day", daily_total.argmax() + 1, "with total", daily_total.max())
print("Worst day overall: Day", daily_total.argmin() + 1, "with total", daily_total.min())

# 6. Slicing specific parts
print("\nBlock 2 (days 11-20), Store C:", weekly[1, :, 2])
print("Days 1-3 for Store A and Store B:\n", sales[0:3, 0:2])

# 7. Boolean indexing: outliers above the 90th percentile
p90 = np.percentile(sales, 90)
outliers = sales[sales > p90]
print(f"\n90th percentile = {p90:.1f}")
print("Outlier values above it:", outliers)
print("Number of outliers:", outliers.size)

# 8. Broadcasting
share = sales / sales.sum(axis=1, keepdims=True) * 100     # each store's % share per day
print("\nDay 1 percentage share per store:", share[0].round(2))

with_tax = sales * 1.18                                    # add 18% GST to every value
print("Day 1 sales including 18% tax:", with_tax[0].round(2))

normalized = (sales - sales.mean(axis=0)) / sales.std(axis=0)   # column-wise normalisation
print("Day 1 normalised values:", normalized[0].round(2))
