"""Run this file to check your answers in exercises.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from course_tools.checker import Checker, expect, printed_by  # noqa: E402,F401

c = Checker(__file__)
c.calls(1, "result", [((80,), "pass"), ((50,), "pass"), ((49,), "fail")],
        "Should exactly 50 pass? Is > or >= right?")
c.calls(2, "even_or_odd", [((4,), "even"), ((7,), "odd"), ((0,), "even")],
        "Use number % 2")
c.calls(3, "ticket_price", [((3,), 0), ((5,), 8), ((17,), 8), ((18,), 12), ((60,), 12)],
        "Test the edges: what should happen at exactly 5 and exactly 18?")
c.calls(4, "bigger", [((3, 9), 9), ((9, 3), 9), ((-5, -2), -2), ((4, 4), 4)],
        "If a > b return one of them, otherwise the other.")
c.calls(5, "fizzbuzz", [((9,), "Fizz"), ((10,), "Buzz"), ((15,), "FizzBuzz"), ((7,), 7)],
        "Check 'divides by both' before the others.")

c.finish()
