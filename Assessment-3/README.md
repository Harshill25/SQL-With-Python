# SQL With Python — Assessment 3

This assessment uses Python's built-in `sqlite3` module to demonstrate joins,
filtering, grouping, and `HAVING` with a company database.

## Run

From this directory, run:

```bash
python main.py
```

The script creates `company_db.db` and the `employees` and `departments`
tables on the first run. It inserts sample rows so all five queries have
visible results. Existing rows are preserved on later runs.

## Queries

1. Employee name with department name
2. Employees earning more than 50,000
3. Department-wise total salary
4. Departments with more than two employees
5. Employees without a department
