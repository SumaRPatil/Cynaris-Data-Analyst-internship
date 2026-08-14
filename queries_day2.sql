--Week 1 Day 2
--TYPES OF JOINS
--Dataset: Retail Suplly chain analytics dataset
--New tables customers, orders and products are created from the same dataset

--1. INNER JOIN
SELECT
o.order_id,
o.order_date,
c.customer_name,
c.city,
o.sales
FROM orders AS o
INNER JOIN customers AS c
ON o.customer_id=c.customer_id;

--LEFT JOIN
SELECT
c.customer_id,
c.customer_name,
o.order_id,
o.sales
FROM customers AS c
LEFT JOIN orders AS o
ON c.customer_id = o.customer_id;

--RIGHT JOIN
SELECT
o.order_id,
o.customer_id,
c.customer_name,
o.sales
FROM customers AS c
RIGHT JOIN orders AS o
ON c.customer_id = o.customer_id;

--FULL OUTER JOIN
SELECT
c.customer_id,
c.customer_name,
o.order_id,
o.sales
FROM customers AS c
FULL OUTER JOIN orders AS o
ON c.customer_id = o.customer_id;

--SELF JOIN
SELECT
c1.customer_name AS customer_1,
c2.customer_name AS customer_2,
c1.city
FROM customers AS c1
JOIN customers AS c2
ON c1.city = c2.city
AND c1.customer_id < c2.customer_id;

-- Duplicate JOIN Demonstration
-- One customer can have multiple orders, so the customer appears
-- once for each matching order.

SELECT
c.customer_id,
c.customer_name,
o.order_id
FROM customers AS c
INNER JOIN orders AS o
ON c.customer_id = o.customer_id;

-- Fixing the result when one row per customer is required
-- Aggregate multiple orders into an order count per customer.

SELECT
c.customer_id,
c.customer_name,
COUNT(o.order_id) AS order_count
FROM customers AS c
LEFT JOIN orders AS o
ON c.customer_id = o.customer_id
GROUP BY
c.customer_id,
c.customer_name;