"""Assessment 3: SQL joins and aggregate queries using SQLite."""

from pathlib import Path
import sqlite3


DB_PATH = Path(__file__).with_name("company_db.db")


def setup_database(connection: sqlite3.Connection) -> None:
    """Create the company tables and add sample rows on the first run."""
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

    # Seed sample data only when the tables are empty, preserving user changes.
    if connection.execute("SELECT COUNT(*) FROM departments").fetchone()[0] == 0:
        connection.executemany(
            "INSERT INTO departments (dept_id, dept_name) VALUES (?, ?)",
            [(1, "Engineering"), (2, "Sales"), (3, "Human Resources"), (4, "Finance")],
        )
    if connection.execute("SELECT COUNT(*) FROM employees").fetchone()[0] == 0:
        connection.executemany(
            "INSERT INTO employees (emp_id, emp_name, dept_id, salary) VALUES (?, ?, ?, ?)",
            [
                (101, "Aarav", 1, 72000),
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
    for row in connection.execute(query):
        print(*row, sep=" | ")


def main() -> None:
    with sqlite3.connect(DB_PATH) as connection:
        setup_database(connection)

        show_results(
            connection,
            "EMPLOYEE NAME AND DEPARTMENT",
            """SELECT e.emp_name, d.dept_name
               FROM employees AS e
               INNER JOIN departments AS d ON e.dept_id = d.dept_id
               ORDER BY e.emp_id""",
        )
        show_results(
            connection,
            "EMPLOYEES EARNING MORE THAN 50,000",
            """SELECT emp_name, salary FROM employees
               WHERE salary > 50000 ORDER BY salary DESC, emp_id""",
        )
        show_results(
            connection,
            "DEPARTMENT-WISE TOTAL SALARY",
            """SELECT d.dept_name, COALESCE(SUM(e.salary), 0) AS total_salary
               FROM departments AS d
               LEFT JOIN employees AS e ON d.dept_id = e.dept_id
               GROUP BY d.dept_id, d.dept_name
               ORDER BY d.dept_id""",
        )
        show_results(
            connection,
            "DEPARTMENTS WITH MORE THAN 2 EMPLOYEES",
            """SELECT d.dept_name, COUNT(e.emp_id) AS employee_count
               FROM departments AS d
               INNER JOIN employees AS e ON d.dept_id = e.dept_id
               GROUP BY d.dept_id, d.dept_name
               HAVING COUNT(e.emp_id) > 2
               ORDER BY d.dept_id""",
        )
        show_results(
            connection,
            "EMPLOYEES WITHOUT A DEPARTMENT",
            """SELECT e.emp_name
               FROM employees AS e
               LEFT JOIN departments AS d ON e.dept_id = d.dept_id
               WHERE d.dept_id IS NULL
               ORDER BY e.emp_id""",
        )


if __name__ == "__main__":
    main()
