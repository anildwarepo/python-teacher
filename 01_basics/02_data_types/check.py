"""Run this file to check your answers in exercises.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from course_tools.checker import Checker, expect, printed_by  # noqa: E402,F401

c = Checker(__file__)
c.value(1, "is_student", True, "Booleans have a capital letter and no quotes.")
c.value(2, "age", 13, "Which function makes a whole number: str, int or float?")
c.value(3, "price", 4.75, "int() can't read a decimal point. What can?")
c.value(4, "label", "Level 9", "Use str(number), and join a space in the middle.")
c.value(5, "total_text", "30", "Convert both to int, add them, then use str().")

c.finish()
