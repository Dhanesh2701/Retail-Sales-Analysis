import pandas as pd

# Load cleaned data
df = pd.read_csv("data/clean_sales.csv")

print("===== BUSINESS INSIGHTS =====")

# 1. Best-selling category
category_sales = df.groupby("Category")["Sales_Amount"].sum()
best_category = category_sales.idxmax()

print("\n1. Best Performing Category:")
print(best_category)
print("Sales:", category_sales.max())


# 2. Best region
region_sales = df.groupby("Region")["Sales_Amount"].sum()
best_region = region_sales.idxmax()

print("\n2. Best Performing Region:")
print(best_region)
print("Sales:", region_sales.max())


# 3. Most popular payment method
payment_counts = df["Payment_Mode"].value_counts()
popular_payment = payment_counts.idxmax()

print("\n3. Most Used Payment Method:")
print(popular_payment)
print("Transactions:", payment_counts.max())


# 4. Average discount
average_discount = df["Discount"].mean()

print("\n4. Average Discount:")
print(round(average_discount * 100, 2), "%")


# 5. Total sales
total_sales = df["Sales_Amount"].sum()

print("\n5. Total Sales:")
print(total_sales)


# 6. Total quantity sold
total_quantity = df["Quantity"].sum()

print("\n6. Total Quantity Sold:")
print(total_quantity)


# 7. Average order value
average_order = df["Sales_Amount"].mean()

print("\n7. Average Sale Amount:")
print(round(average_order, 2))


print("\n===== INSIGHTS COMPLETED =====")