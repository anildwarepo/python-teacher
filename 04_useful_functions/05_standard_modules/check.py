"""Run this file to check your answers in exercises.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from course_tools.checker import Checker, expect, printed_by  # noqa: E402,F401

from datetime import date

c = Checker(__file__)
c.calls(1, "longest_side", [((3, 4), 5.0), ((5, 12), 13.0)], "math.sqrt(...) and don't forget import math")


def dice(student):
    rolls = student.roll_dice(300)
    expect("the type of roll_dice(300)", type(rolls).__name__, "list")
    expect("how many rolls in roll_dice(300)", len(rolls), 300)
    expect("the different numbers rolled", sorted(set(rolls)), [1, 2, 3, 4, 5, 6])


c.custom(2, "roll_dice", dice, "random.randint(1, 6), once for each roll.")
c.calls(3, "favourite", [((["a", "b", "b"],), "b"), (([5],), 5)], "Unwrap the list, then the tuple: [0][0]")
c.calls(4, "days_between", [((date(2026, 1, 1), date(2026, 1, 31)), 30)], "(end - start).days")


def password(student):
    result = student.make_password(200)
    expect("the type of make_password(200)", type(result).__name__, "str")
    expect("the length of make_password(200)", len(result), 200)
    allowed = set("abcdefghijklmnopqrstuvwxyz0123456789")
    expect("characters that aren't allowed", sorted(set(result) - allowed), [])
    expect("are two passwords different?", student.make_password(30) != student.make_password(30), True)


c.custom(5, "make_password", password, "Put every allowed character in one string and use random.choice.")

c.finish()
