"""Run this file to check your answers in exercises.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from course_tools.checker import Checker, expect, printed_by  # noqa: E402,F401

c = Checker(__file__)
c.value(1, "first_letter", "D", "The first position is 0, not 1.")
c.value(2, "shout", "DRAGON", "Which method makes upper case? Did you add ()?")
c.value(3, "start", "Drag", "A slice stops BEFORE its second number.")
c.value(4, "sentence", "Sam is 14 years old", "Put f before the quote and use {name} and {age}.")
c.value(5, "clean_name", "Ada Lovelace", "Try .strip() and then .title()")

c.finish()
