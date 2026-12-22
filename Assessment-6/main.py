"""Assessment 6: Transaction Management using SQLite."""

import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("accounts.db")


def setup_database(connection):
    connection.execute("""
        CREATE TABLE IF NOT EXISTS accounts (
            account_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            balance REAL NOT NULL CHECK(balance >= 0)
        )
    """)

    if connection.execute(
        "SELECT COUNT(*) FROM accounts"
    ).fetchone()[0] == 0:

        connection.executemany(
            "INSERT INTO accounts VALUES (?, ?, ?)",
            [
                (101, "Aarav", 10000),
                (102, "Diya", 8000),
            ]
        )

    connection.commit()


def show_accounts(connection, title):
    print(f"\n===== {title} =====")

    for row in connection.execute(
        "SELECT * FROM accounts ORDER BY account_id"
    ):
        print(*row, sep=" | ")


def main():

    connection = sqlite3.connect(DB_PATH)

    setup_database(connection)

    # Task 1: Start a transaction
    print("\n===== TASK 1: START TRANSACTION =====")

    connection.execute("BEGIN TRANSACTION")
    print("Transaction started successfully.")

    connection.rollback()

    # Task 2: Insert record into accounts
    print("\n===== TASK 2: INSERT ACCOUNT =====")

    connection.execute("BEGIN TRANSACTION")

    connection.execute(
        "INSERT INTO accounts VALUES (?, ?, ?)",
        (103, "Kabir", 12000)
    )

    connection.commit()

    print("New account inserted successfully.")
    show_accounts(connection, "ACCOUNTS AFTER INSERT")

    # Task 3: Rollback changes
    print("\n===== TASK 3: ROLLBACK CHANGES =====")

    connection.execute("BEGIN TRANSACTION")

    connection.execute(
        "UPDATE accounts SET balance = 5000 WHERE account_id = 101"
    )

    print("Balance temporarily changed.")

    connection.rollback()

    print("Changes rolled back successfully.")
    show_accounts(connection, "ACCOUNTS AFTER ROLLBACK")

    # Task 4: Commit valid transactions
    print("\n===== TASK 4: COMMIT VALID TRANSACTION =====")

    connection.execute("BEGIN TRANSACTION")

    connection.execute(
        "UPDATE accounts SET balance = balance + 2000 "
        "WHERE account_id = 101"
    )

    connection.commit()

    print("Valid transaction committed successfully.")
    show_accounts(connection, "ACCOUNTS AFTER COMMIT")

    # Task 5: Transfer money between accounts
    print("\n===== TASK 5: MONEY TRANSFER =====")

    sender_id = 101
    receiver_id = 102
    amount = 3000

    try:
        connection.execute("BEGIN TRANSACTION")

        sender = connection.execute(
            "SELECT balance FROM accounts WHERE account_id = ?",
            (sender_id,)
        ).fetchone()

        receiver = connection.execute(
            "SELECT balance FROM accounts WHERE account_id = ?",
            (receiver_id,)
        ).fetchone()

        if sender is None or receiver is None:
            raise ValueError("Account not found.")

        if sender[0] < amount:
            raise ValueError("Insufficient balance.")

        connection.execute(
            "UPDATE accounts SET balance = balance - ? "
            "WHERE account_id = ?",
            (amount, sender_id)
        )

        connection.execute(
            "UPDATE accounts SET balance = balance + ? "
            "WHERE account_id = ?",
            (amount, receiver_id)
        )

        connection.commit()

        print(f"Rs. {amount} transferred successfully.")

    except Exception as error:
        connection.rollback()
        print("Transfer failed:", error)

    show_accounts(connection, "FINAL ACCOUNT BALANCES")

    connection.close()


if __name__ == "__main__":
    main()