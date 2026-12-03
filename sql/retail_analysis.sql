use retail_sales_db;
select count(*) as total_records
from retail_sales;
select * from retail_sales limit 10;
use retail_sales_db;
select sum(Sales_Amount) as total_sales from retail_sales;
select avg(sales_amount) as Average_sale from retail_sales;
select sum(quantity) as Total_Quantity_Sold from retail_sales;
select category,sum(sales_amount) as total_sales
from retail_sales 
group by category 
order by total_sales desc;
select Region,
sum(sales_amount) as total_sales
from retail_sales
group by region
order by total_sales desc;
use retail_sales_db;
select product,
sum(sales_amount) as total_sales
from retail_sales
group by product
order by total_sales desc;
select payment_mode,
sum(sales_amount) as total_sales,
count(*) as total_transactions
from retail_sales
group by payment_mode
order by total_sales desc;
select date_format(order_Date, '%y-%m') as sales_month,
sum(sales_amount)as monthly_sales
from retail_sales
group by sales_month
order by sales_month;
select customer_id, 
sum(sales_amount) as total_sales,
count(order_id) as total_orders
from retail_sales
group by customer_id
order by total_sales desc
limit 10;
select city, region,
sum(sales_amount) as total_sales,
count(order_id) as total_orders
from retail_sales
group by city, region
order by total_sales desc;
select year(order_date) as sales_year,
sum(sales_amount) as total_sales,
sum(quantity) as total_quantity,
count(order_id) as total_orders
from retail_sales
group by year(order_date)
order by sales_year;
select discount,
count(order_id) as total_orders,
sum(sales_amount) as total_sales,
avg(sales_amount) as average_sales
from retail_sales
group by discount
order by discount;
select category,
region,
sum(sales_amount) as total_sales,
sum(quantity) as total_quantity,
count(order_id) as total_orders
from retail_sales
group by category, region
order by total_sales desc;