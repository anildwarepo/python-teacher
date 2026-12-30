"""Run this file to check your answers in exercises.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from course_tools.checker import Checker, expect, printed_by  # noqa: E402,F401

c = Checker(__file__)
c.value(1, "average", 77.5, "Which happens first, + or / ? Do you need brackets?")


def share(student):
    expect("each_gets", student.each_gets, 6)
    expect("left_over", student.left_over, 2)


c.custom(2, "sharing sweets", share, "One needs // and the other needs %.")
c.value(3, "area", 81, "side to the power of 2")
c.value(4, "is_even", True, "What is the remainder when an even number is divided by 2?")
c.value(5, "can_ride", True, "height >= 140 and (... or ...)")

c.finish()
