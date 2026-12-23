import sqlite3

conn = sqlite3.connect("company.db")
cursor = conn.cursor()

# Create Tables
cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    customer_id INTEGER PRIMARY KEY,
    name TEXT,
    city TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    order_date TEXT,
    amount REAL,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
)
""")

# Insert Sample Data
cursor.executemany("""
INSERT OR IGNORE INTO customers VALUES (?, ?, ?)
""", [
    (1, "Amit", "Surat"),
    (2, "Neha", "Ahmedabad"),
    (3, "Rahul", "Vadodara"),
    (4, "Priya", "Mumbai")
])

cursor.executemany("""
INSERT OR IGNORE INTO orders VALUES (?, ?, ?, ?)
""", [
    (101, 1, "2026-01-10", 30000),
    (102, 2, "2026-01-15", 45000),
    (103, 1, "2026-02-05", 25000),
    (104, 3, "2026-02-12", 15000),
    (105, 4, "2026-03-01", 50000),
    (106, 2, "2026-03-10", 20000)
])

conn.commit()

# TASK 1: Add Index
print("\n===== TASK 1: CREATE INDEX =====")

cursor.execute("""
CREATE INDEX IF NOT EXISTS idx_orders_customer_id
ON orders(customer_id)
""")

conn.commit()
print("Index created successfully on orders.customer_id")

# TASK 2: EXPLAIN QUERY PLAN
print("\n===== TASK 2: EXPLAIN QUERY PLAN =====")

cursor.execute("""
EXPLAIN QUERY PLAN
SELECT * FROM orders
WHERE customer_id = 1
""")

for row in cursor.fetchall():
    print(row)

# TASK 3: Optimize Slow JOIN Query
print("\n===== TASK 3: OPTIMIZED JOIN QUERY =====")

# Query before optimization
print("\nBefore Optimization:")

cursor.execute("""
EXPLAIN QUERY PLAN
SELECT customers.name, orders.amount
FROM customers
JOIN orders
ON customers.customer_id = orders.customer_id
WHERE orders.customer_id = 1
""")

for row in cursor.fetchall():
    print(row)

# Optimized Query
print("\nAfter Optimization:")

cursor.execute("""
SELECT c.name, o.amount
FROM customers c
JOIN orders o
ON c.customer_id = o.customer_id
WHERE o.customer_id = 1
""")

for row in cursor.fetchall():
    print(row)

# Check optimized query plan
print("\nOptimized Query Execution Plan:")

cursor.execute("""
EXPLAIN QUERY PLAN
SELECT c.name, o.amount
FROM customers c
JOIN orders o
ON c.customer_id = o.customer_id
WHERE o.customer_id = 1
""")

for row in cursor.fetchall():
    print(row)

# TASK 4: When Index Should Not Be Used
print("\n===== TASK 4: WHEN INDEX SHOULD NOT BE USED =====")

print("1. Small tables with very few records.")
print("2. Columns with very few unique values.")
print("3. Tables with frequent INSERT, UPDATE and DELETE operations.")
print("4. When most records need to be retrieved.")
print("5. When an index requires too much storage.")

conn.close()