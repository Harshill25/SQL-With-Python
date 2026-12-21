# SQL With Python — Assessment 4

This assessment uses Python's built-in `sqlite3` module for subqueries,
aggregate comparisons, and finding the second-highest distinct salary.

## Run

From this directory, run:

```powershell
py main.py
```

The script creates `company_db.db` and its tables on the first run, then adds
sample employees and departments, including Amit. Existing rows are preserved
on later runs.

## Queries

1. Employees earning more than the average salary
2. Department(s) with the highest total salary, including ties
3. Employee(s) with the second-highest distinct salary
4. Employees in the same department as Amit (excluding Amit)
