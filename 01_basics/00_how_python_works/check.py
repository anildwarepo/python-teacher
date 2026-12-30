"""Run this file to check your answers in exercises.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from course_tools.checker import Checker, expect, printed_by  # noqa: E402,F401

c = Checker(__file__)
c.value(1, "first_word", "banana", "What does Python do with a line that starts with #?")
c.value(2, "printed_number", 8, "What is stored in points at the moment of the print?")
c.value(3, "lines_before_crash", 2, "oops has no quotes and was never created. What ran before it?")
c.value(4, "lines_with_bad_grammar", 0, "Is a bracket missing? When does Python check the grammar?")
c.value(5, "error_name", "SyntaxError", "Run cannot_start.py and read the last line.")

c.finish()
