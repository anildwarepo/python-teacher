"""Module 7 practice 2: Pocket money tracker"""

import sqlite3
from datetime import date
from pathlib import Path

DATABASE = Path(__file__).parent / "money.db"


def open_database():
    db = sqlite3.connect(DATABASE)
    db.execute("""
        CREATE TABLE IF NOT EXISTS payments (
            id INTEGER PRIMARY KEY,
            day TEXT,
            category TEXT,
            note TEXT,
            amount REAL
        )
    """)
    return db


def add_payment(db, category, note, amount):
    with db:
        db.execute(
            "INSERT INTO payments (day, category, note, amount) VALUES (?, ?, ?, ?)",
            (str(date.today()), category, note, amount),
        )


def get_balance(db):
    # COALESCE gives 0 when there are no payments, because SUM would give NULL.
    return db.execute("SELECT COALESCE(SUM(amount), 0) FROM payments").fetchone()[0]


def get_spending(db):
    # Spending is negative, so the minus sign turns it into a positive number.
    return db.execute("""
        SELECT category, -SUM(amount)
        FROM payments
        WHERE amount < 0
        GROUP BY category
        ORDER BY SUM(amount)
    """).fetchall()


def main():
    db = open_database()
    while True:
        print("\n1. Add  2. Balance  3. Spending  4. Quit")
        choice = input("Choose: ").strip()
        if choice == "1":
            category = input("Category? ").strip().lower()
            note = input("Note? ").strip()
            try:
                amount = float(input("Amount (use - for spending)? "))
            except ValueError:
                print("The amount must be a number.")
                continue
            add_payment(db, category, note, amount)
        elif choice == "2":
            print(f"Balance: ${get_balance(db):.2f}")
        elif choice == "3":
            for category, spent in get_spending(db):
                print(f"  {category}: ${spent:.2f}")
        elif choice == "4":
            break
        else:
            print("Please choose from 1 to 4.")
    db.close()


if __name__ == "__main__":
    main()
