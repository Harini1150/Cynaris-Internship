
# Week 11, Day 3
# Apache Superset - Custom Dashboard for Stakeholders
# Project: EDA on Indian Business Dataset

import pandas as pd
from pathlib import Path

# 1. Load dataset
file_path = Path(__file__).resolve().parent / "data" / "indian_business_orders.csv"
df = pd.read_csv(file_path)

# 2. Dataset overview
print("\n===== DATASET OVERVIEW =====")
print("Total records:", len(df))
print("Total columns:", len(df.columns))

# 3. Convert Order Date to datetime
df["Order Date"] = pd.to_datetime(
    df["Order Date"], format="%Y-%m-%d", errors="coerce"
)

print("Invalid or missing dates:", df["Order Date"].isna().sum())

# 4. Calculate business KPIs
total_sales = df["Amount"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()
profit_margin = (total_profit / total_sales) * 100

print("\n===== BUSINESS KPIs =====")
print(f"Total Sales: INR {total_sales:,.2f}")
print(f"Total Profit: INR {total_profit:,.2f}")
print(f"Total Orders: {total_orders}")
print(f"Profit Margin: {profit_margin:.2f}%")

# 5. Sales by category - Bar chart validation
category_sales = df.groupby("Category")["Amount"].sum()

print("\n===== SALES BY CATEGORY =====")
print(category_sales)

# 6. Monthly sales - Line chart validation
df["Month"] = df["Order Date"].dt.to_period("M")
monthly_sales = df.groupby("Month")["Amount"].sum()

print("\n===== MONTHLY SALES =====")
print(monthly_sales)

# 7. Sales distribution - Pie chart validation
sales_share = (category_sales / total_sales) * 100

print("\n===== SALES DISTRIBUTION (%) =====")
print(sales_share.round(2))

# 8. City and category sales - Table validation
sales_details = (
    df.groupby(["City", "Category"])["Amount"]
    .sum()
    .reset_index()
    .sort_values("Amount", ascending=False)
)

print("\n===== TOP 10 SALES DETAILS =====")
print(sales_details.head(10).to_string(index=False))

# 9. Verify category totals
assert abs(category_sales.sum() - total_sales) < 0.01

print("\nCategory sales validation successful.")
print("W11D3 Python analysis completed.")
