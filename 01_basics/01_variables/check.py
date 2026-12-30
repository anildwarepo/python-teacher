"""Run this file to check your answers in exercises.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from course_tools.checker import Checker, expect, printed_by  # noqa: E402,F401

c = Checker(__file__)
c.value(1, "city", "Paris", "Did you use quotes and a capital P?")
c.value(2, "days_in_week", 7, "Use the number 7, without quotes.")
c.value(3, "new_points", 75, "Add 25 to points.")
c.value(4, "stickers", 7, "stickers -= ... takes away from what is already there.")


def swap(student):
    expect("left", student.left, "sun")
    expect("right", student.right, "moon")


c.custom(5, "swap left and right", swap, "Look at the 'Several at once' example in lesson.py.")

c.finish()
