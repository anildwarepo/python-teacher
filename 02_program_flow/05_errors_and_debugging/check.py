"""Run this file to check your answers in exercises.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from course_tools.checker import Checker, expect, printed_by  # noqa: E402,F401

c = Checker(__file__)
c.calls(1, "safe_divide", [((10, 4), 2.5), ((5, 0), 0)], "Put the division inside try.")
c.calls(2, "read_score", [(("85",), 85), (("hello",), -1), (("",), -1)],
        "int(text) raises a ValueError when the text isn't a number.")


def age_check(student):
    expect("check_age(13)", student.check_age(13), 13)
    try:
        student.check_age(-1)
    except ValueError:
        return
    expect("check_age(-1)", "no error", "a ValueError")


c.custom(3, "check_age", age_check, 'if age < 0: raise ValueError("...")')
c.calls(4, "broken_average", [(([2, 4, 6],), 4.0), (([10],), 10.0), (([1, 2],), 1.5)],
        "Where should total = 0 go? How many numbers are there?")
c.calls(5, "broken_biggest", [(([3, 9, 4],), 9), (([-5, -2, -9],), -2)],
        "Check the direction of < and the starting value.")

c.finish()
