"""Run this file to check your answers in exercises.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from course_tools.checker import Checker, expect, printed_by  # noqa: E402,F401

SHOP = [{"name": "pen", "price": 2}, {"name": "bag", "price": 30}, {"name": "book", "price": 10}]
c = Checker(__file__)
c.calls(1, "add_one", [(([1, 5],), [2, 6]), (([],), [])], "[number + 1 for ...]")
c.calls(2, "starting_with", [((["cat", "dog", "cow"], "c"), ["cat", "cow"])], "The if goes at the end.")
c.calls(3, "word_lengths", [((["hi", "hello"],), [2, 5])], "[len(word) for ...]")
c.calls(4, "square_table", [((3,), {1: 1, 2: 4, 3: 9})], "{key: value for ...} and does your range include n?")
c.calls(5, "can_afford", [((SHOP, 10), ["PEN", "BOOK"]), ((SHOP, 1), [])], 'item["name"].upper() goes on the left.')

c.finish()
