import pandas as pd

# Load cleaned dataset
df = pd.read_csv("data/clean_sales.csv")

print("===== SALES ANALYSIS =====")

# Basic information
print("\nTotal Records:", len(df))
print("Total Sales:", df["Sales_Amount"].sum())
print("Average Sales:", df["Sales_Amount"].mean())
print("Total Quantity Sold:", df["Quantity"].sum())

# Highest and lowest sales
print("\nHighest Sale:", df["Sales_Amount"].max())
print("Lowest Sale:", df["Sales_Amount"].min())

# Sales by category
print("\n===== SALES BY CATEGORY =====")
print(df.groupby("Category")["Sales_Amount"].sum())

# Sales by region
print("\n===== SALES BY REGION =====")
print(df.groupby("Region")["Sales_Amount"].sum())

# Sales by payment mode
print("\n===== SALES BY PAYMENT MODE =====")
print(df.groupby("Payment_Mode")["Sales_Amount"].sum())