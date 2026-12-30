"""Run this file to check your answers in exercises.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from course_tools.checker import Checker, expect, printed_by  # noqa: E402,F401

c = Checker(__file__)
c.value(1, "age_in_2030", 17, "typed_year is text. Convert it first.")
c.value(2, "price_text", "$7.50", "Use {price:.2f} and put the $ before the {.")
c.value(3, "area", 24, "Convert both numbers with int().")
c.value(4, "total_text", "Total: 12.35", "{total:.2f} rounds for you.")
c.value(5, "weather", "21.5C is 70.7F", "Use float(), then the formula, then an f-string with :.1f")

c.finish()
