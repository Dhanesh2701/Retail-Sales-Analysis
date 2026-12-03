import pandas as pd
df=pd.read_csv("data/raw_sales.csv")
print("===== BEFORE CLEANING =====")
print("Rows and columns:", df.shape)
df = df.drop_duplicates()
df = df[df["Quantity"] > 0]
df = df[df["Unit_Price"] > 0]
df = df[df["Sales_Amount"] > 0]
df.to_csv("data/clean_sales.csv", index=False)

print("\n===== AFTER CLEANING =====")
print("Rows and columns:", df.shape)

print("\nClean dataset created successfully!")