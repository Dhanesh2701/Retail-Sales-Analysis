import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

np.random.seed(42)
random.seed(42)

num_records = 5000

products = {
    "Laptop": ("Electronics", 55000),
    "Smartphone": ("Electronics", 25000),
    "Headphones": ("Electronics", 3000),
    "Keyboard": ("Electronics", 1800),
    "Office Chair": ("Furniture", 8500),
    "Desk": ("Furniture", 12000),
    "Bookshelf": ("Furniture", 6500),
    "Backpack": ("Accessories", 2200),
    "Watch": ("Accessories", 5000),
    "Shoes": ("Fashion", 3500),
    "T-Shirt": ("Fashion", 1200),
    "Jeans": ("Fashion", 2500),
}

regions = {
    "Chennai": "South",
    "Bangalore": "South",
    "Hyderabad": "South",
    "Mumbai": "West",
    "Pune": "West",
    "Delhi": "North",
    "Jaipur": "North",
    "Kolkata": "East",
    "Bhubaneswar": "East",
}

payment_modes= ["UPI","Credit card","Debit card","Cash","Net Banking"]

start_date = datetime(2024,1,1)
end_date = datetime(2025,12,31)

date_range =(end_date - start_date).days

data=[]

for i in range(num_records):
    order_id = f"ORD{i+1001:05}"
    customer_id = f"CUST{random.randint(1001,1800)}"

    order_date = start_date+timedelta(
        days=random.randint(0, date_range)
    )

    city = random.choice(list(regions.keys()))
    region = regions[city]
    product = random.choice(list(products.keys()))
    category, unit_price = products[product]

    quantity = random.randint(1, 5)

    discount = random.choice([
        0,
        0.05,
        0.10,
        0.15,
        0.20
    ])

    payment_mode = random.choice(payment_modes)

    total_amount = quantity * unit_price * (1 - discount)

    data.append([
        order_id,
        order_date.strftime("%Y-%m-%d"),
        customer_id,
        product,
        category,
        region,
        city,
        quantity,
        unit_price,
        discount,
        round(total_amount, 2),
        payment_mode
    ])


# Create DataFrame
columns = [
    "Order_ID",
    "Order_Date",
    "Customer_ID",
    "Product",
    "Category",
    "Region",
    "City",
    "Quantity",
    "Unit_Price",
    "Discount",
    "Sales_Amount",
    "Payment_Mode"
]

df = pd.DataFrame(data, columns=columns)

# Save dataset
output_path = "data/raw_sales.csv"

df.to_csv(output_path, index=False)

print("Dataset created successfully!")
print(f"Number of records: {len(df)}")
print(f"Saved to: {output_path}")

print("\nFirst 5 records:")
print(df.head())

