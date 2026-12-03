import pandas as pd

df = pd.read_csv("data/raw_sales.csv")

print("===== DATASET SHAPE =====")
print(df.shape)

print("\n===== COLUMN NAMES =====")
print(df.columns.tolist())

print("\n===== FIRST 5 ROWS =====")
print(df.head())

print("\n===== DATA TYPES =====")
print(df.dtypes)

print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

print("\n===== DUPLICATE ROWS =====")
print(df.duplicated().sum())

print("\n===== BASIC STATISTICS =====")
print(df.describe())

print("\n===== UNIQUE VALUES =====")

for column in df.columns:
    print(f"{column}: {df[column].nunique()}")
print("\n===== DATA VALIDATION =====")

print("\nQuantity values:")
print(sorted(df["Quantity"].unique()))

print("\nDiscount values:")
print(sorted(df["Discount"].unique()))

print("\nCategories:")
print(df["Category"].unique())

print("\nRegions:")
print(df["Region"].unique())

print("\nPayment modes:")
print(df["Payment_Mode"].unique())

print("\nNegative sales:")
print((df["Sales_Amount"] < 0).sum())

print("\nZero sales:")
print((df["Sales_Amount"] == 0).sum())

print("\nNegative quantity:")
print((df["Quantity"] < 0).sum())    