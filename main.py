import sqlite3

# Connect to Database
connection = sqlite3.connect("student.db")
cursor = connection.cursor()

# Task 1: Display All Student Records
print("\n===== TASK 1: ALL STUDENT RECORDS =====")

cursor.execute("SELECT * FROM students")
records = cursor.fetchall()

for student in records:
    print(student)


# Task 2: Display Name and Department
print("\n===== TASK 2: NAME AND DEPARTMENT =====")

cursor.execute("SELECT name, department FROM students")
records = cursor.fetchall()

for student in records:
    print(student)


# Task 3: Students With Marks Greater Than 75
print("\n===== TASK 3: MARKS GREATER THAN 75 =====")

cursor.execute("SELECT * FROM students WHERE marks > 75")
records = cursor.fetchall()

for student in records:
    print(student)


# Task 4: Display Students From CSE Department
print("\n===== TASK 4: CSE DEPARTMENT STUDENTS =====")

cursor.execute("SELECT * FROM students WHERE department = 'CSE'")
records = cursor.fetchall()

for student in records:
    print(student)


# Task 5: Sort Students By Marks
print("\n===== TASK 5: STUDENTS SORTED BY MARKS =====")

cursor.execute("SELECT * FROM students ORDER BY marks DESC")
records = cursor.fetchall()

for student in records:
    print(student)


# Task 6: Display Top 3 Scorers
print("\n===== TASK 6: TOP 3 SCORERS =====")

cursor.execute("SELECT * FROM students ORDER BY marks DESC LIMIT 3")
records = cursor.fetchall()

for student in records:
    print(student)


# Close Database Connection
connection.close()

print("\nAll 6 Tasks Completed Successfully!")