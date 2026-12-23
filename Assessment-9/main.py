import sqlite3

conn = sqlite3.connect("employee.db")
cursor = conn.cursor()

# Create Tables
cursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
    emp_id INTEGER PRIMARY KEY,
    emp_name TEXT,
    salary INTEGER,
    hire_date TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS employee_archive (
    emp_id INTEGER,
    emp_name TEXT,
    salary INTEGER,
    hire_date TEXT
)
""")

# Insert Sample Data
cursor.execute("DELETE FROM employees")
cursor.execute("DELETE FROM employee_archive")

employees = [
    (1, "Amit", 80000, "2026-08-10"),
    (2, "Neha", 70000, "2026-09-15"),
    (3, "Rahul", 60000, "2026-10-20"),
    (4, "Priya", 80000, "2025-05-10"),
    (5, "Karan", 50000, "2026-11-05"),
    (6, "Amit", 80000, "2026-08-10"),
    (7, "Riya", 60000, "2026-12-01")
]

cursor.executemany(
    "INSERT INTO employees VALUES (?, ?, ?, ?)",
    employees
)

archive = [
    (1, "Amit", 80000, "2026-08-10"),
    (3, "Rahul", 60000, "2026-10-20"),
    (8, "Jay", 45000, "2025-04-10")
]

cursor.executemany(
    "INSERT INTO employee_archive VALUES (?, ?, ?, ?)",
    archive
)

conn.commit()

# TASK 1: Find Nth Highest Salary
print("\n===== TASK 1: NTH HIGHEST SALARY =====")

n = 2

cursor.execute("""
SELECT DISTINCT salary
FROM employees
ORDER BY salary DESC
LIMIT 1 OFFSET ?
""", (n - 1,))

result = cursor.fetchone()
print(f"{n}nd Highest Salary:", result[0] if result else "Not Found")

# TASK 2: Remove Duplicate Records
print("\n===== TASK 2: REMOVE DUPLICATE RECORDS =====")

cursor.execute("""
DELETE FROM employees
WHERE emp_id NOT IN (
    SELECT MIN(emp_id)
    FROM employees
    GROUP BY emp_name, salary, hire_date
)
""")

conn.commit()

print("Duplicate records removed successfully.")

cursor.execute("""
SELECT * FROM employees
ORDER BY emp_id
""")

for row in cursor.fetchall():
    print(row)

# TASK 3: Records Common in Two Tables
print("\n===== TASK 3: COMMON RECORDS =====")

cursor.execute("""
SELECT emp_id, emp_name, salary, hire_date
FROM employees

INTERSECT

SELECT emp_id, emp_name, salary, hire_date
FROM employee_archive
""")

for row in cursor.fetchall():
    print(row)

# TASK 4: Employees Hired in Last 6 Months
print("\n===== TASK 4: LAST 6 MONTHS HIRES =====")

cursor.execute("""
SELECT emp_name, hire_date
FROM employees
WHERE date(hire_date) >= date('now', '-6 months')
AND date(hire_date) <= date('now')
ORDER BY hire_date
""")

for row in cursor.fetchall():
    print(row)

# TASK 5: Find Continuous Duplicate Values
print("\n===== TASK 5: CONTINUOUS DUPLICATE VALUES =====")

cursor.execute("""
CREATE TABLE IF NOT EXISTS attendance (
    id INTEGER PRIMARY KEY,
    status TEXT
)
""")

cursor.execute("DELETE FROM attendance")

attendance_data = [
    (1, "Present"),
    (2, "Present"),
    (3, "Present"),
    (4, "Absent"),
    (5, "Present"),
    (6, "Present"),
    (7, "Absent"),
    (8, "Absent")
]

cursor.executemany(
    "INSERT INTO attendance VALUES (?, ?)",
    attendance_data
)

conn.commit()

cursor.execute("""
SELECT status, COUNT(*) AS consecutive_count,
       MIN(id) AS start_id,
       MAX(id) AS end_id
FROM (
    SELECT id, status,
           id - ROW_NUMBER() OVER (
               PARTITION BY status ORDER BY id
           ) AS grp
    FROM attendance
)
GROUP BY status, grp
HAVING COUNT(*) >= 2
ORDER BY start_id
""")

for row in cursor.fetchall():
    print(row)

conn.close()