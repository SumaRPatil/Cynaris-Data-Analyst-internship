--Cynaris Data Analyst Intenship
--Author: Suma R Patil
--Week 1 Day 1- SQL Fundamentals
--Dataset: Retail Suplly chain sales dataset
--Database: SQLite

--Query 1: Basic SELECT
--This displays the selected columns from the sales table
SELECT 
"Order ID", "Order Date", "Customer Name", "Category", "Sales", "Profit"
FROM sales;

--Query 2: WHERE
--This displays the orders where the sales are greater than 1000
SELECT "Order ID","Customer Name","Sales"
FROM sales
WHERE Sales>1000;

--Query 3: WHERE with AND
--Displays the orders from Technology category with sales grater than 5000
SELECT "Order ID", "Customer Name","Category","Sales"
FROM sales
WHERE Category='Technology' AND Sales>5000;

--Query 4: WHERE with OR
--Displays orders from either East or West regions
SELECT "Order ID", "Customer Name","Region","Sales"
FROM sales
WHERE Region='East' OR Region='West';

--Query 5: WHERE with NOT
--Displays orders that are not in the Furniture category
SELECT "Order ID", "Customer Name","Category","Sales"
FROM sales
WHERE NOT Category='Furniture';

--Query 6: LIKE
--Displays the names of the customers whose names start with the letter "A"
SELECT "Customer ID","Customer Name", "City","State","Country"
FROM sales WHERE "Customer Name" LIKE "A%";

--Query 7: IN
Displays the orders whose sub categories have Chairs, Tables, Binders
SELECT "Order ID", "Customer Name", "Sub-category","Sales"
FROM Sales
WHERE "Sub-Category" IN ('Chairs','Tables','Binders');

--Query 8: BETWEEN
--Displays the orders where Sales are between 500 and 2000
SELECT "Order ID", "Customer name","Sales"
FROM sales
WHERE SALES BETWEEN 500 AND 2000;

--Query 9: IS NULL
-- Check for records with missing Postal Code values
-- Dataset contains no NULL values in this column
SELECT "Order ID","Customer Name","City","State","Postal Code"
FROM sales
WHERE "Postal Code" IS NULL;

-- Query 10: Combined conditions
-- Find profitable orders between 1000 and 5000
-- from the East or West regions
SELECT "Order ID","Customer Name","Region","Category","Sales","Profit"
FROM sales
WHERE Sales BETWEEN 1000 AND 5000
AND Profit > 0
AND Region IN ('East', 'West');