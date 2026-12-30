"""PROJECT 3: Grade tracker (solution)"""

import csv
import sqlite3
from pathlib import Path

FOLDER = Path(__file__).parent


class GradeBook:
    """Stores students and grades in a SQLite database."""

    def __init__(self, path):
        self.db = sqlite3.connect(path)
        self.db.execute("PRAGMA foreign_keys = ON")
        self.db.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL UNIQUE
            )
        """)
        self.db.execute("""
            CREATE TABLE IF NOT EXISTS grades (
                id INTEGER PRIMARY KEY,
                student_id INTEGER NOT NULL REFERENCES students(id),
                subject TEXT NOT NULL,
                score REAL NOT NULL
            )
        """)

    def add_student(self, name):
        """Add a student. Raise a ValueError if the name is already used."""
        if not name:
            raise ValueError("The name can't be empty.")
        try:
            with self.db:                      # commits, or rolls back on an error
                self.db.execute("INSERT INTO students (name) VALUES (?)", (name,))
        except sqlite3.IntegrityError:         # the UNIQUE rule was broken
            raise ValueError(f"{name} is already in the grade book.")

    def add_grade(self, name, subject, score):
        """Add a grade. Raise a ValueError for a bad score or an unknown student."""
        if not 0 <= score <= 100:
            raise ValueError("The score must be from 0 to 100.")
        row = self.db.execute("SELECT id FROM students WHERE name = ?", (name,)).fetchone()
        if row is None:
            raise ValueError(f"There is no student called {name}.")
        with self.db:
            self.db.execute(
                "INSERT INTO grades (student_id, subject, score) VALUES (?, ?, ?)",
                (row[0], subject, score),
            )

    def report(self):
        """Return rows of (name, number of grades, average), best average first."""
        # A student with no grades has an average of None. DESC puts those last.
        return self.db.execute("""
            SELECT students.name, COUNT(grades.id), AVG(grades.score)
            FROM students
            LEFT JOIN grades ON grades.student_id = students.id
            GROUP BY students.id
            ORDER BY AVG(grades.score) DESC, students.name
        """).fetchall()

    def export_csv(self, path):
        """Write the report to a CSV file."""
        with open(path, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["name", "grades", "average"])
            writer.writerows(self.report())

    def close(self):
        self.db.close()


def ask_score():
    """Ask for a score and return it as a number."""
    try:
        return float(input("Score: "))
    except ValueError:
        raise ValueError("The score must be a number.")


def show_report(book):
    """Print the report as a neat table."""
    print(f"{'Name':12} {'Grades':>6} {'Average':>8}")      # > lines up on the right
    for name, count, average in book.report():
        average_text = "-" if average is None else f"{average:.1f}"
        print(f"{name:12} {count:6} {average_text:>8}")


def handle(book, choice):
    """Do what the user chose. This may raise a ValueError."""
    if choice == "1":
        name = input("Name: ").strip()
        book.add_student(name)
        print(f"Added {name}.")
    elif choice == "2":
        name = input("Name: ").strip()
        subject = input("Subject: ").strip()
        book.add_grade(name, subject, ask_score())
        print("Grade saved.")
    elif choice == "3":
        show_report(book)
    elif choice == "4":
        folder = FOLDER / "output"
        folder.mkdir(exist_ok=True)
        book.export_csv(folder / "report.csv")
        print("Saved to output/report.csv")
    else:
        print("Please choose from 1 to 5.")


def main():
    book = GradeBook(FOLDER / "grades.db")
    while True:
        print("\n1. Add student  2. Add grade  3. Report  4. Export CSV  5. Quit")
        choice = input("Choose: ").strip()
        if choice == "5":
            break
        try:
            handle(book, choice)
        except ValueError as error:
            print(error)
    book.close()
    print("Goodbye!")


if __name__ == "__main__":
    main()
