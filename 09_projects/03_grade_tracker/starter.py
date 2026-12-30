"""PROJECT 3: Grade tracker (starter)

Fill in the TODOs in order. Run the program after each one.
"""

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
        # TODO 1: create the grades table: id, student_id, subject, score
        #         student_id should be: INTEGER NOT NULL REFERENCES students(id)

    def add_student(self, name):
        """Add a student. Raise a ValueError if the name is already used."""
        # TODO 2: INSERT. A duplicate name raises sqlite3.IntegrityError.

    def add_grade(self, name, subject, score):
        """Add a grade. Raise a ValueError for a bad score or an unknown student."""
        # TODO 3: check the score, find the student's id, then INSERT

    def report(self):
        """Return rows of (name, number of grades, average), best average first."""
        # TODO 4: LEFT JOIN, GROUP BY, ORDER BY
        return []

    def export_csv(self, path):
        """Write the report to a CSV file."""
        # TODO 5

    def close(self):
        self.db.close()


def main():
    book = GradeBook(FOLDER / "grades.db")
    while True:
        print("\n1. Add student  2. Add grade  3. Report  4. Export CSV  5. Quit")
        choice = input("Choose: ")
        if choice == "5":
            break
        # TODO 6: choices 1 to 4. Catch ValueError and print the message.
        print("That choice isn't built yet.")
    book.close()
    print("Goodbye!")


if __name__ == "__main__":
    main()
