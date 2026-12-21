"""Assessment 4: subqueries and salary ranking with SQLite."""

from pathlib import Path
import sqlite3


DB_PATH = Path(__file__).with_name("company_db.db")


def setup_database(connection: sqlite3.Connection) -> None:
    connection.executescript(
        """
        CREATE TABLE IF NOT EXISTS departments (
            dept_id INTEGER PRIMARY KEY,
            dept_name VARCHAR(50) NOT NULL
        );
        CREATE TABLE IF NOT EXISTS employees (
            emp_id INTEGER PRIMARY KEY,
            emp_name VARCHAR(50) NOT NULL,
            dept_id INTEGER,
            salary INTEGER NOT NULL,
            FOREIGN KEY (dept_id) REFERENCES departments (dept_id)
        );
        """
    )

    if connection.execute("SELECT COUNT(*) FROM departments").fetchone()[0] == 0:
        connection.executemany(
            "INSERT INTO departments (dept_id, dept_name) VALUES (?, ?)",
            [(1, "Engineering"), (2, "Sales"), (3, "Human Resources"), (4, "Finance")],
        )
    if connection.execute("SELECT COUNT(*) FROM employees").fetchone()[0] == 0:
        connection.executemany(
            "INSERT INTO employees (emp_id, emp_name, dept_id, salary) VALUES (?, ?, ?, ?)",
            [
                (101, "Amit", 1, 72000),
                (102, "Diya", 1, 68000),
                (103, "Kabir", 1, 54000),
                (104, "Meera", 2, 61000),
                (105, "Rohan", 2, 48000),
                (106, "Isha", 3, 50000),
                (107, "Neel", None, 43000),
            ],
        )
    connection.commit()


def show_results(connection: sqlite3.Connection, title: str, query: str) -> None:
    print(f"\n===== {title} =====")
    rows = connection.execute(query).fetchall()
    if rows:
        for row in rows:
            print(*row, sep=" | ")
    else:
        print("No matching records.")


def main() -> None:
    with sqlite3.connect(DB_PATH) as connection:
        setup_database(connection)

        show_results(
            connection,
            "EMPLOYEES EARNING MORE THAN AVERAGE SALARY",
            """SELECT emp_name, salary
               FROM employees
               WHERE salary > (SELECT AVG(salary) FROM employees)
               ORDER BY salary DESC, emp_id""",
        )
        show_results(
            connection,
            "DEPARTMENT(S) WITH THE HIGHEST TOTAL SALARY",
            """WITH department_totals AS (
                   SELECT d.dept_id, d.dept_name, COALESCE(SUM(e.salary), 0) AS total_salary
                   FROM departments AS d
                   LEFT JOIN employees AS e ON e.dept_id = d.dept_id
                   GROUP BY d.dept_id, d.dept_name
               )
               SELECT dept_name, total_salary
               FROM department_totals
               WHERE total_salary = (SELECT MAX(total_salary) FROM department_totals)
               ORDER BY dept_id""",
        )
        show_results(
            connection,
            "EMPLOYEE(S) WITH THE SECOND-HIGHEST DISTINCT SALARY",
            """SELECT emp_name, salary
               FROM employees
               WHERE salary = (
                   SELECT DISTINCT salary
                   FROM employees
                   ORDER BY salary DESC
                   LIMIT 1 OFFSET 1
               )
               ORDER BY emp_id""",
        )
        show_results(
            connection,
            "EMPLOYEES IN THE SAME DEPARTMENT AS AMIT",
            """SELECT emp_name, dept_id
               FROM employees
               WHERE dept_id IN (
                   SELECT dept_id FROM employees
                   WHERE emp_name = 'Amit' AND dept_id IS NOT NULL
               )
               AND emp_name <> 'Amit'
               ORDER BY emp_id""",
        )


if __name__ == "__main__":
    main()
