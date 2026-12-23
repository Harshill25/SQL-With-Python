import sqlite3

conn = sqlite3.connect("mess.db")
cursor = conn.cursor()

cursor.execute("PRAGMA foreign_keys = ON")

# ==========================================
# 1. CREATE TABLES
# ==========================================

cursor.executescript("""
CREATE TABLE IF NOT EXISTS students (
    student_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    department TEXT,
    phone TEXT UNIQUE
);

CREATE TABLE IF NOT EXISTS mess_plans (
    plan_id INTEGER PRIMARY KEY,
    plan_name TEXT NOT NULL,
    monthly_fee REAL NOT NULL
);

CREATE TABLE IF NOT EXISTS subscriptions (
    subscription_id INTEGER PRIMARY KEY,
    student_id INTEGER,
    plan_id INTEGER,
    start_date TEXT,
    end_date TEXT,
    status TEXT,
    FOREIGN KEY(student_id) REFERENCES students(student_id),
    FOREIGN KEY(plan_id) REFERENCES mess_plans(plan_id)
);

CREATE TABLE IF NOT EXISTS meals (
    meal_id INTEGER PRIMARY KEY,
    meal_name TEXT NOT NULL,
    meal_type TEXT,
    meal_date TEXT
);

CREATE TABLE IF NOT EXISTS attendance (
    attendance_id INTEGER PRIMARY KEY,
    student_id INTEGER,
    meal_id INTEGER,
    status TEXT,
    FOREIGN KEY(student_id) REFERENCES students(student_id),
    FOREIGN KEY(meal_id) REFERENCES meals(meal_id)
);

CREATE TABLE IF NOT EXISTS payments (
    payment_id INTEGER PRIMARY KEY,
    student_id INTEGER,
    amount REAL,
    payment_date TEXT,
    payment_status TEXT,
    FOREIGN KEY(student_id) REFERENCES students(student_id)
);
""")

# ==========================================
# 2. INSERT SAMPLE DATA
# ==========================================

cursor.executescript("""
INSERT OR IGNORE INTO students VALUES
(1, 'Amit', 'BCA', '9876543210'),
(2, 'Neha', 'BBA', '9876543211'),
(3, 'Rahul', 'BCA', '9876543212'),
(4, 'Priya', 'BCom', '9876543213'),
(5, 'Karan', 'BCA', '9876543214');

INSERT OR IGNORE INTO mess_plans VALUES
(1, 'Full Meal', 3000),
(2, 'Lunch Only', 1800),
(3, 'Dinner Only', 1600);

INSERT OR IGNORE INTO subscriptions VALUES
(1, 1, 1, '2026-12-01', '2026-12-31', 'Active'),
(2, 2, 2, '2026-12-01', '2026-12-31', 'Active'),
(3, 3, 1, '2026-12-01', '2026-12-31', 'Active'),
(4, 4, 3, '2026-12-01', '2026-12-31', 'Inactive'),
(5, 5, 2, '2026-12-01', '2026-12-31', 'Active');

INSERT OR IGNORE INTO meals VALUES
(1, 'Gujarati Thali', 'Lunch', '2026-12-20'),
(2, 'Paneer Sabji', 'Dinner', '2026-12-20'),
(3, 'Dal Rice', 'Lunch', '2026-12-21'),
(4, 'Roti Sabji', 'Dinner', '2026-12-21'),
(5, 'Gujarati Thali', 'Lunch', '2026-12-22');

INSERT OR IGNORE INTO attendance VALUES
(1, 1, 1, 'Present'),
(2, 2, 1, 'Present'),
(3, 3, 1, 'Absent'),
(4, 1, 2, 'Present'),
(5, 2, 2, 'Absent'),
(6, 3, 2, 'Present'),
(7, 1, 3, 'Present'),
(8, 4, 3, 'Present'),
(9, 5, 3, 'Present'),
(10, 2, 4, 'Present'),
(11, 3, 4, 'Absent'),
(12, 5, 5, 'Present');

INSERT OR IGNORE INTO payments VALUES
(1, 1, 3000, '2026-12-02', 'Paid'),
(2, 2, 1800, '2026-12-03', 'Paid'),
(3, 3, 3000, '2026-12-04', 'Paid'),
(4, 4, 1600, '2026-12-05', 'Pending'),
(5, 5, 1800, '2026-12-06', 'Paid');
""")

conn.commit()

# ==========================================
# HELPER FUNCTION
# ==========================================

def run_query(title, query):
    print("\n" + "=" * 55)
    print(title)
    print("=" * 55)

    cursor.execute(query)
    rows = cursor.fetchall()

    if rows:
        for row in rows:
            print(row)
    else:
        print("No records found.")

# ==========================================
# 3. FIFTEEN BUSINESS QUERIES
# ==========================================

# 1. Display all students
run_query("TASK 1: ALL STUDENTS",
          "SELECT * FROM students")

# 2. Display active subscriptions
run_query("TASK 2: ACTIVE SUBSCRIPTIONS",
          """SELECT s.name, p.plan_name, sub.status
             FROM subscriptions sub
             JOIN students s ON sub.student_id = s.student_id
             JOIN mess_plans p ON sub.plan_id = p.plan_id
             WHERE sub.status = 'Active'""")

# 3. Count students in each mess plan
run_query("TASK 3: STUDENTS PER PLAN",
          """SELECT p.plan_name, COUNT(sub.student_id)
             FROM mess_plans p
             LEFT JOIN subscriptions sub ON p.plan_id = sub.plan_id
             GROUP BY p.plan_id""")

# 4. Total monthly revenue collected
run_query("TASK 4: TOTAL REVENUE",
          """SELECT SUM(amount)
             FROM payments
             WHERE payment_status = 'Paid'""")

# 5. Students with pending payments
run_query("TASK 5: PENDING PAYMENTS",
          """SELECT s.name, p.amount
             FROM payments p
             JOIN students s ON p.student_id = s.student_id
             WHERE p.payment_status = 'Pending'""")

# 6. Attendance count for each meal
run_query("TASK 6: MEAL ATTENDANCE",
          """SELECT m.meal_name, m.meal_type,
                    COUNT(a.attendance_id)
             FROM meals m
             LEFT JOIN attendance a ON m.meal_id = a.meal_id
             WHERE a.status = 'Present'
             GROUP BY m.meal_id""")

# 7. Most popular meal
run_query("TASK 7: MOST POPULAR MEAL",
          """SELECT m.meal_name, COUNT(a.attendance_id) AS total
             FROM meals m
             JOIN attendance a ON m.meal_id = a.meal_id
             WHERE a.status = 'Present'
             GROUP BY m.meal_id
             ORDER BY total DESC
             LIMIT 1""")

# 8. Attendance history of each student
run_query("TASK 8: STUDENT ATTENDANCE",
          """SELECT s.name, m.meal_name, m.meal_date, a.status
             FROM attendance a
             JOIN students s ON a.student_id = s.student_id
             JOIN meals m ON a.meal_id = m.meal_id
             ORDER BY s.student_id""")

# 9. Daily present students count
run_query("TASK 9: DAILY ATTENDANCE",
          """SELECT m.meal_date, COUNT(a.attendance_id)
             FROM meals m
             JOIN attendance a ON m.meal_id = a.meal_id
             WHERE a.status = 'Present'
             GROUP BY m.meal_date""")

# 10. Revenue collected from each student
run_query("TASK 10: STUDENT PAYMENT REPORT",
          """SELECT s.name, SUM(p.amount)
             FROM students s
             JOIN payments p ON s.student_id = p.student_id
             WHERE p.payment_status = 'Paid'
             GROUP BY s.student_id""")

# 11. Students who never attended a meal
run_query("TASK 11: STUDENTS WITH NO ATTENDANCE",
          """SELECT s.name
             FROM students s
             LEFT JOIN attendance a ON s.student_id = a.student_id
             WHERE a.attendance_id IS NULL""")

# 12. Highest paying student
run_query("TASK 12: HIGHEST PAYING STUDENT",
          """SELECT s.name, SUM(p.amount) AS total_paid
             FROM students s
             JOIN payments p ON s.student_id = p.student_id
             WHERE p.payment_status = 'Paid'
             GROUP BY s.student_id
             ORDER BY total_paid DESC
             LIMIT 1""")

# 13. Total absent count per student
run_query("TASK 13: STUDENT ABSENCE REPORT",
          """SELECT s.name, COUNT(a.attendance_id) AS absent_days
             FROM students s
             JOIN attendance a ON s.student_id = a.student_id
             WHERE a.status = 'Absent'
             GROUP BY s.student_id""")

# 14. Meal-wise present and absent report
run_query("TASK 14: MEAL-WISE ATTENDANCE REPORT",
          """SELECT m.meal_name,
                    SUM(CASE WHEN a.status = 'Present' THEN 1 ELSE 0 END),
                    SUM(CASE WHEN a.status = 'Absent' THEN 1 ELSE 0 END)
             FROM meals m
             LEFT JOIN attendance a ON m.meal_id = a.meal_id
             GROUP BY m.meal_id""")

# 15. Students paying more than average payment
run_query("TASK 15: ABOVE AVERAGE PAYMENTS",
          """SELECT s.name, p.amount
             FROM students s
             JOIN payments p ON s.student_id = p.student_id
             WHERE p.payment_status = 'Paid'
             AND p.amount > (
                 SELECT AVG(amount)
                 FROM payments
                 WHERE payment_status = 'Paid'
             )""")

# ==========================================
# 4. QUERY OPTIMIZATION
# ==========================================

print("\n" + "=" * 55)
print("QUERY OPTIMIZATION")
print("=" * 55)

# Create indexes
cursor.executescript("""
CREATE INDEX IF NOT EXISTS idx_subscriptions_status
ON subscriptions(status);

CREATE INDEX IF NOT EXISTS idx_payments_date
ON payments(payment_date);

CREATE INDEX IF NOT EXISTS idx_attendance_student_meal
ON attendance(student_id, meal_id);
""")

conn.commit()

print("\nThree indexes created successfully.")

# Check query execution plans
optimization_queries = [
    ("OPTIMIZATION 1: SUBSCRIPTION SEARCH",
     """SELECT * FROM subscriptions
        WHERE status = 'Active'"""),

    ("OPTIMIZATION 2: PAYMENT DATE SEARCH",
     """SELECT * FROM payments
        WHERE payment_date >= '2026-12-01'"""),

    ("OPTIMIZATION 3: ATTENDANCE SEARCH",
     """SELECT * FROM attendance
        WHERE student_id = 1 AND meal_id = 1""")
]

for title, query in optimization_queries:
    print("\n" + title)
    cursor.execute("EXPLAIN QUERY PLAN " + query)
    for row in cursor.fetchall():
        print(row)

print("\nDatabase created successfully!")
conn.close()