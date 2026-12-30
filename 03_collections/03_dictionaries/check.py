"""Run this file to check your answers in exercises.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from course_tools.checker import Checker, expect, printed_by  # noqa: E402,F401

MENU = {"pizza": 8, "juice": 3}
c = Checker(__file__)
c.calls(1, "make_person", [(("Ana", 13), {"name": "Ana", "age": 13})], "Keys need quotes: \"name\"")
c.calls(2, "get_price", [((MENU, "pizza"), 8), ((MENU, "sushi"), 0)], ".get() can take a default value.")
c.calls(3, "order_total", [((MENU, ["pizza", "juice", "juice"]), 14), ((MENU, []), 0), ((MENU, ["sushi"]), 0)],
        "Start a total at 0 and add each price.")
c.calls(4, "count_words", [((["hi", "yo", "hi"],), {"hi": 2, "yo": 1}), (([],), {})],
        "Look at the counting pattern in README.md.")
c.calls(5, "flip", [(({"a": 1, "b": 2},), {1: "a", 2: "b"})], "Loop over .items() and fill a new dictionary.")

c.finish()
