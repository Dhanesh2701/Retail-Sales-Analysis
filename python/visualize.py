import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv("data/clean_sales.csv")

# 1. Sales by Category
category_sales = df.groupby("Category")["Sales_Amount"].sum()

plt.figure(figsize=(8, 5))
category_sales.plot(kind="bar")
plt.title("Total Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales Amount")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("data/sales_by_category.png")
plt.show()


# 2. Sales by Region
region_sales = df.groupby("Region")["Sales_Amount"].sum()

plt.figure(figsize=(8, 5))
region_sales.plot(kind="bar")
plt.title("Total Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales Amount")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("data/sales_by_region.png")
plt.show()


# 3. Payment Mode Distribution
payment_counts = df["Payment_Mode"].value_counts()

plt.figure(figsize=(7, 7))
payment_counts.plot(kind="pie", autopct="%1.1f%%")
plt.title("Payment Mode Distribution")
plt.ylabel("")
plt.tight_layout()
plt.savefig("data/payment_mode_distribution.png")
plt.show()

print("All charts created successfully!")
