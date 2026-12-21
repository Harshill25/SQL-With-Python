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


# Task 7: Count Total Number of Students
print("\n===== TASK 7: TOTAL NUMBER OF STUDENTS =====")

cursor.execute("SELECT COUNT(*) FROM students")
total_students = cursor.fetchone()[0]
print(f"Total students: {total_students}")


# Task 8: Find Average Marks
print("\n===== TASK 8: AVERAGE MARKS =====")

cursor.execute("SELECT AVG(marks) FROM students")
average_marks = cursor.fetchone()[0]
print(f"Average marks: {average_marks:.2f}" if average_marks is not None else "No marks available")


# Task 9: Find Highest and Lowest Marks
print("\n===== TASK 9: HIGHEST AND LOWEST MARKS =====")

cursor.execute("SELECT MAX(marks), MIN(marks) FROM students")
highest_marks, lowest_marks = cursor.fetchone()
print(f"Highest marks: {highest_marks}")
print(f"Lowest marks: {lowest_marks}")


# Task 10: Find Department-Wise Average Marks
print("\n===== TASK 10: DEPARTMENT-WISE AVERAGE MARKS =====")

cursor.execute("""
    SELECT department, AVG(marks)
    FROM students
    GROUP BY department
    ORDER BY department
""")

for department, average in cursor.fetchall():
    print(f"{department}: {average:.2f}")


# Task 11: Display Departments With Average Marks Greater Than 70
print("\n===== TASK 11: DEPARTMENTS WITH AVERAGE MARKS ABOVE 70 =====")

cursor.execute("""
    SELECT department, AVG(marks)
    FROM students
    GROUP BY department
    HAVING AVG(marks) > 70
    ORDER BY department
""")

departments = cursor.fetchall()
if departments:
    for department, average in departments:
        print(f"{department}: {average:.2f}")
else:
    print("No departments have an average above 70.")


# Close Database Connection
connection.close()

print("\nAll 11 Tasks Completed Successfully!")
