--TOTAL REVENUE

SELECT
SUM(
oi.quantity * p.selling_price
) AS total_revenue
FROM order_items oi
JOIN products p
ON oi.product_id = p.product_id;

--TOTAL PROFIT
SELECT
SUM(
oi.quantity *
(p.selling_price - p.cost_price)
) AS total_profit
FROM order_items oi
JOIN products p
ON oi.product_id = p.product_id;

--TOP 10 PRODUCT
SELECT
p.product_name,
SUM(oi.quantity) AS total_quantity
FROM order_items oi
JOIN products p
ON oi.product_id = p.product_id
GROUP BY p.product_name
ORDER BY total_quantity DESC
LIMIT 10;

--BEST CITIES
SELECT
c.city,
SUM(
oi.quantity * p.selling_price
) AS revenue
FROM customers c
JOIN orders o
ON c.customer_id = o.customer_id
JOIN order_items oi
ON o.order_id = oi.order_id
JOIN products p
ON oi.product_id = p.product_id
GROUP BY c.city
ORDER BY revenue DESC;

--CATEGORY PERFORMANCE
SELECT
p.category,
SUM(
oi.quantity * p.selling_price
) AS revenue
FROM order_items oi
JOIN products p
ON oi.product_id = p.product_id
GROUP BY p.category
ORDER BY revenue DESC;

--MONTHLY SALES TREND
SELECT
substr(order_date,1,7) AS month,
COUNT(order_id) AS total_orders
FROM orders
GROUP BY month
ORDER BY month;

--CUSTOMER SEGMENT ANALYSIS
SELECT
c.segment,
SUM(
oi.quantity * p.selling_price
) AS revenue
FROM customers c
JOIN orders o
ON c.customer_id = o.customer_id
JOIN order_items oi
ON o.order_id = oi.order_id
JOIN products p
ON oi.product_id = p.product_id
GROUP BY c.segment;

--DELIVERY PERFORMANCE
SELECT
status,
COUNT(*) AS total_orders
FROM orders
GROUP BY status;

--TOP CUSTOMERS
SELECT
c.customer_name,
SUM(
oi.quantity * p.selling_price
) AS revenue
FROM customers c
JOIN orders o
ON c.customer_id = o.customer_id
JOIN order_items oi
ON o.order_id = oi.order_id
JOIN products p
ON oi.product_id = p.product_id
GROUP BY c.customer_name
ORDER BY revenue DESC
LIMIT 10;

--HIGH PROFIT PRODUCTS
SELECT
p.product_name,
SUM(
oi.quantity *
(p.selling_price - p.cost_price)
) AS profit
FROM order_items oi
JOIN products p
ON oi.product_id = p.product_id
GROUP BY p.product_name
ORDER BY profit DESC
LIMIT 10;

-- Find cancelled order percentage
SELECT
ROUND(
100.0 * SUM(
CASE WHEN status='Cancelled' THEN 1 ELSE 0 END
) / COUNT(*),
2
) AS cancelled_percentage
FROM orders;

-- Find average order quantity
SELECT
AVG(quantity) AS avg_quantity
FROM order_items;
