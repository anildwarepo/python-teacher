"""Run this file to check your answers in exercises.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from course_tools.checker import Checker, expect, printed_by  # noqa: E402,F401

from library_data import make_database

c = Checker(__file__)


def query(number, name, expected, hint, ordered=False):
    def test(student):
        sql = getattr(student, name)
        if not sql.strip():
            expect(name, "no SQL yet (not started)", "some SQL")
        rows = make_database().execute(sql).fetchall()
        expect(f"the rows from {name}", rows if ordered else sorted(rows, key=str), expected)

    c.custom(number, name, test, hint)


query(1, "borrowed", [("Holes", "Ana"), ("The Hobbit", "Ben"), ("Wonder", "Ana")],
      "SELECT the title first, then the name. JOIN ... ON books.reader_id = readers.id")
query(2, "ana_books", [("Holes",), ("Wonder",)], "Add WHERE readers.name = 'Ana'")
query(3, "everyone", [("Ana", "Holes"), ("Ana", "Wonder"), ("Ben", "The Hobbit"), ("Cy", None)],
      "FROM readers LEFT JOIN books ON ...")
query(4, "book_counts", [("Ana", 2), ("Ben", 1), ("Cy", 0)],
      "GROUP BY readers.id and COUNT(books.id), then ORDER BY", ordered=True)

c.finish()
