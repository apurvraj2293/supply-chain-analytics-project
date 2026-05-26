import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import os

# CONNECT DATABASE
conn = sqlite3.connect("supply_chain.db")

# CREATE CHARTS FOLDER
if not os.path.exists("charts"):
    os.makedirs("charts")

# QUERY 1 - CATEGORY REVENUE
query1 = """
SELECT
p.category,
SUM(oi.quantity * p.selling_price) AS revenue
FROM order_items oi
JOIN products p
ON oi.product_id = p.product_id
GROUP BY p.category
ORDER BY revenue DESC
"""

df1 = pd.read_sql(query1, conn)

plt.figure(figsize=(8,5))
plt.bar(df1["category"], df1["revenue"])

plt.title("Revenue by Category")
plt.xlabel("Category")
plt.ylabel("Revenue")

plt.tight_layout()

plt.savefig("charts/revenue_by_category.png")

plt.close()

# =========================
# QUERY 2 - TOP CITIES
# =========================

query2 = """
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
ORDER BY revenue DESC
"""

df2 = pd.read_sql(query2, conn)

plt.figure(figsize=(8,5))
plt.bar(df2["city"], df2["revenue"])

plt.title("Revenue by City")
plt.xlabel("City")
plt.ylabel("Revenue")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("charts/revenue_by_city.png")

plt.close()

# =========================
# QUERY 3 - MONTHLY SALES
# =========================

query3 = """
SELECT
substr(order_date,1,7) AS month,
COUNT(order_id) AS total_orders
FROM orders
GROUP BY month
ORDER BY month
"""

df3 = pd.read_sql(query3, conn)

plt.figure(figsize=(10,5))

plt.plot(
df3["month"],
df3["total_orders"],
marker='o'
)

plt.title("Monthly Orders Trend")
plt.xlabel("Month")
plt.ylabel("Orders")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("charts/monthly_orders_trend.png")

plt.close()

# =========================
# QUERY 4 - TOP PRODUCTS
# =========================

query4 = """
SELECT
p.product_name,
SUM(oi.quantity) AS total_quantity
FROM order_items oi
JOIN products p
ON oi.product_id = p.product_id
GROUP BY p.product_name
ORDER BY total_quantity DESC
LIMIT 10
"""

df4 = pd.read_sql(query4, conn)

plt.figure(figsize=(10,5))

plt.bar(
df4["product_name"],
df4["total_quantity"]
)

plt.title("Top 10 Products")
plt.xlabel("Product")
plt.ylabel("Quantity Sold")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("charts/top_products.png")

plt.close()

# =========================
# QUERY 5 - ORDER STATUS
# =========================

query5 = """
SELECT
status,
COUNT(*) AS total_orders
FROM orders
GROUP BY status
"""

df5 = pd.read_sql(query5, conn)

plt.figure(figsize=(6,6))

plt.pie(
df5["total_orders"],
labels=df5["status"],
autopct='%1.1f%%'
)

plt.title("Order Status Distribution")

plt.tight_layout()

plt.savefig("charts/order_status_distribution.png")

plt.close()

print("\nALL CHARTS CREATED SUCCESSFULLY")
print("Charts saved inside charts folder")

conn.close()