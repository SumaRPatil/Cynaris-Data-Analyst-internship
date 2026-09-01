-- ============================================================
-- CHECKPOINT 2: BASELINE METRICS
-- ============================================================


-- 1. Total number of transactions

SELECT
    COUNT(*) AS total_transactions
FROM sales;


-- 2. Total units sold

SELECT
    SUM(Units) AS total_units_sold
FROM sales;


-- 3. Total gross revenue

SELECT
    ROUND(SUM(Units * Unit_Price), 2) AS total_gross_revenue
FROM sales;


-- 4. Number of unique products

SELECT
    COUNT(DISTINCT Product_ID) AS unique_products
FROM sales;


-- 5. Number of regions

SELECT
    COUNT(DISTINCT City) AS number_of_regions
FROM sales;


-- 6. Return rate

SELECT
    ROUND(
        100.0 * SUM(
            CASE
                WHEN Return_Flag = 1 THEN 1
                ELSE 0
            END
        ) / COUNT(*),
        2
    ) AS return_rate_percent
FROM sales;


-- 7. Demand by product

SELECT
    Product_ID,
    SUM(Units) AS total_units_sold,
    ROUND(SUM(Units * Unit_Price), 2) AS gross_revenue
FROM sales
GROUP BY Product_ID
ORDER BY total_units_sold DESC;


-- 8. Demand by region

SELECT
    City,
    SUM(Units) AS total_units_sold,
    ROUND(SUM(Units * Unit_Price), 2) AS gross_revenue,
    COUNT(*) AS transaction_count
FROM sales
GROUP BY City
ORDER BY total_units_sold DESC;


-- 9. Monthly demand

SELECT
    strftime('%Y-%m', Date) AS month,
    SUM(Units) AS total_units_sold
FROM sales
GROUP BY month
ORDER BY month;


-- 10. Product stock coverage

SELECT
    Product_ID,
    Stock_Units,
    Avg_Monthly_Sales,
    ROUND(
        CAST(Stock_Units AS FLOAT) /
        NULLIF(Avg_Monthly_Sales, 0),
        2
    ) AS stock_months
FROM products
ORDER BY stock_months DESC;