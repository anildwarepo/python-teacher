"""Run this file to check your answers in exercises.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from course_tools.checker import Checker, expect, printed_by  # noqa: E402,F401

from games_data import make_database

c = Checker(__file__)


def query(number, name, expected, hint, ordered=True):
    def test(student):
        sql = getattr(student, name)
        if sql is None:
            expect(name, None, "some SQL")
        rows = make_database().execute(sql).fetchall()
        expect(f"the rows from {name}", rows if ordered else sorted(rows), expected)

    c.custom(number, name, test, hint)


query(1, "over_20", [("Moon Farm", 25.0), ("Star Miner", 30.0), ("Sword Saga", 60.0)],
      "SELECT title, price FROM games WHERE ...", ordered=False)
query(2, "puzzle_games", [("Block Drop",), ("Word Maze",)], "WHERE genre = 'puzzle'", ordered=False)
query(3, "top_3", [("Sword Saga", 4.9), ("Moon Farm", 4.8), ("Star Miner", 4.5)], "ORDER BY rating DESC, then LIMIT")
query(4, "average_rating", [(25.9 / 6,)], "AVG(rating)")
query(5, "genre_counts", [("action", 2), ("puzzle", 2), ("sim", 2)], "SELECT genre, COUNT(*) ... GROUP BY genre ORDER BY genre")

c.finish()
