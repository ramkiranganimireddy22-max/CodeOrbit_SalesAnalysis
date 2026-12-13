from pathlib import Path
import pandas as pd

folder = Path(__file__).resolve().parent

# 1. Load data
df = pd.read_csv(folder / "sales.csv", parse_dates=["Order Date"])
df["Total"] = df["Quantity"] * df["Price"]

# 2. Key metrics
print("Total orders:", len(df))
print("Total sales:", df["Total"].sum())
print("Average order value:", round(df["Total"].mean(), 2))

# 3. Top products by sales
print("\nTop products by sales:")
print(df.groupby("Product")["Total"].sum().sort_values(ascending=False))

print("\nTop products by quantity:")
print(df.groupby("Product")["Quantity"].sum().sort_values(ascending=False))

# 4. Group by category, city and month
print("\nSales by category:")
print(df.groupby("Category")["Total"].sum())

print("\nSales by city:")
print(df.groupby("City")["Total"].sum().sort_values(ascending=False))

print("\nSales by month:")
print(df.groupby(df["Order Date"].dt.strftime("%Y-%m"))["Total"].sum())
