"""Run this file to check your answers in exercises.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from course_tools.checker import Checker, expect, printed_by  # noqa: E402,F401

c = Checker(__file__)
c.calls(1, "sum_to", [((4,), 10), ((1,), 1), ((100,), 5050)],
        "Does your range include n itself? Is return after the loop?")
c.calls(2, "count_letter", [(("banana", "a"), 3), (("hello", "z"), 0), (("", "a"), 0)],
        "Start a counter at 0 and add 1 when the letters match.")
c.calls(3, "backwards", [(("cat",), "tac"), (("",), ""), (("Python",), "nohtyP")],
        "letter + answer puts the new letter at the front.")
c.calls(4, "days_to_goal", [((1, 8), 3), ((5, 5), 0), ((3, 100), 6)],
        "while money < goal: double the money and count a day.")
c.calls(5, "is_prime", [((2,), True), ((7,), True), ((9,), False), ((1,), False), ((25,), False), ((97,), True)],
        "Only return True after the loop has tried EVERY number.")

c.finish()
