"""
Data Cleaning & Reporting Automation
Run:
    python automation.py
"""

import os
import pandas as pd
import matplotlib.pyplot as plt

BASE = os.path.dirname(os.path.abspath(__file__))
INPUT = os.path.join(BASE, "raw_data.csv")
OUTPUT = os.path.join(BASE, "output")
CHARTS = os.path.join(OUTPUT, "charts")
os.makedirs(CHARTS, exist_ok=True)

df = pd.read_csv(INPUT)
initial_rows = len(df)

# Remove duplicate records
duplicates_removed = int(df.duplicated().sum())
df = df.drop_duplicates().copy()

# Standardize text fields
for col in ["Customer_Name", "City", "Category", "Status"]:
    df[col] = df[col].astype("string").str.strip()

df["Status"] = df["Status"].str.title()

# Convert data types
df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")
df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce")

# Handle missing values
df["Sales"] = df["Sales"].fillna(df["Sales"].median())
df["Order_Date"] = df["Order_Date"].fillna(df["Order_Date"].dropna().sort_values().iloc[len(df["Order_Date"].dropna())//2])

# Derived field
df["Month"] = df["Order_Date"].dt.strftime("%Y-%m")

# Save cleaned data
df.to_csv(os.path.join(OUTPUT, "cleaned_data.csv"), index=False)

# Create summaries
category = df.groupby("Category", as_index=False).agg(
    Orders=("Customer_ID", "count"),
    Total_Sales=("Sales", "sum"),
    Average_Sales=("Sales", "mean")
).sort_values("Total_Sales", ascending=False)

city = df.groupby("City", as_index=False).agg(
    Orders=("Customer_ID", "count"),
    Total_Sales=("Sales", "sum")
).sort_values("Total_Sales", ascending=False)

status = df.groupby("Status", as_index=False).agg(
    Orders=("Customer_ID", "count"),
    Total_Sales=("Sales", "sum")
)

# Export Excel report
with pd.ExcelWriter(os.path.join(OUTPUT, "automated_report.xlsx"), engine="openpyxl") as writer:
    df.to_excel(writer, sheet_name="Cleaned Data", index=False)
    category.to_excel(writer, sheet_name="Category Summary", index=False)
    city.to_excel(writer, sheet_name="City Summary", index=False)
    status.to_excel(writer, sheet_name="Status Summary", index=False)

# Charts
for title, data, x, y, filename in [
    ("Sales by Category", category, "Category", "Total_Sales", "sales_by_category.png"),
    ("Sales by City", city, "City", "Total_Sales", "sales_by_city.png"),
    ("Orders by Status", status, "Status", "Orders", "orders_by_status.png")
]:
    plt.figure(figsize=(8, 5))
    plt.bar(data[x], data[y])
    plt.title(title)
    plt.xlabel(x)
    plt.ylabel(y)
    plt.xticks(rotation=25)
    plt.tight_layout()
    plt.savefig(os.path.join(CHARTS, filename), dpi=160)
    plt.close()

print("Automation completed successfully.")
print(f"Rows before cleaning: {initial_rows}")
print(f"Rows after cleaning:  {len(df)}")
print(f"Duplicates removed:   {duplicates_removed}")
print(f"Total sales:           {df['Sales'].sum():,.2f}")
