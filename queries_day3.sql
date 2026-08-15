--Week 1 Day 3
--SQL Aggregations

--COUNT
--Count of total sales records
SELECT COUNT(*) AS Total_records
FROM Sales;

--SUM
--Calculate total sales revenue
SELECT SUM(Sales) AS Total_sales
FROM Sales;

--AVG
--Calculate average sales value
SELECT AVG(Sales) AS Average_sales
FROM Sales;

--MAX and MIN
--Find highest and lowest sales value
SELECT 
MAX(Sales) AS Highest_value,
MIN(Sales) AS Lowest_vale
FROM Sales;

--GROUP BY
--Sales performance by region
SELECT
Region,
COUNT(*) AS order_count,
SUM(sales) AS Total_sales,
AVG(Sales) AS Average_sales
FROM Sales
GROUP BY Region
ORDER BY Total_sales DESC;


--Sales performance by product category
SELECT 
Category,
SUM(Sales) AS Total_sales,
AVG(Sales) AS Avg_sales,
MAX(Sales) AS Highest_sale,
MIN(Sales) AS Lowest_sale
FROM sales
GROUP BY Category
ORDER BY Total_sales DESC;

--Sales by Region and Category
SELECT 
Region,Category,
COUNT(*) AS order_count,
SUM(Sales) AS Total_sales,
AVG(Sales) AS Avg_sales,
MAX(Sales) AS Highest_sale,
MIN(Sales) AS Lowest_sale
FROM sales
GROUP BY Region,Category
ORDER BY Region,Total_sales DESC;

--Monthly Sales performance
SELECT
strftime('%Y-%m', "Order Date") AS sales_month,
COUNT(*) AS order_count,
SUM(Sales) AS total_sales,
AVG(Sales) AS average_sales
FROM sales
GROUP BY sales_month
ORDER BY sales_month;

--Filter aggregated regional sales using HAVING
SELECT
Region,
COUNT(*) AS order_count,
SUM(Sales) AS total_sales
FROM sales
GROUP BY Region
HAVING SUM(Sales) > 100000
ORDER BY total_sales DESC;

--WINDOW:SUM OVER()
--Running total of sales using a window function
SELECT
    "Order Date",
    "Order ID",
    Sales,
    SUM(Sales) OVER (
        ORDER BY "Order Date", "Order ID"
    ) AS running_total_sales
FROM sales
ORDER BY
    "Order Date",
    "Order ID";