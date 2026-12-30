"""Run this file to check your answers in exercises.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from course_tools.checker import Checker, expect, printed_by  # noqa: E402,F401

c = Checker(__file__)
c.calls(1, "ends", [(([4, 5, 6],), [4, 6]), ((["a"],), ["a", "a"])],
        "items[0] and items[-1], inside square brackets.")
c.calls(2, "average", [(([80, 90],), 85.0), (([],), 0)], "sum() and len() help. Check for an empty list first.")
c.calls(3, "only_even", [(([1, 2, 3, 4],), [2, 4]), (([1, 3],), [])], "Start with [] and append.")


def doubling(student):
    numbers = [1, 2, 3]
    expect("double_all([1, 2, 3])", student.double_all(numbers), [2, 4, 6])
    expect("the original list afterwards", numbers, [1, 2, 3])


c.custom(4, "double_all", doubling, "Append to a new list. Don't change numbers.")
c.calls(5, "longest_word", [((["hi", "hello", "hey"],), "hello"), ((["cat", "dog"],), "cat")],
        "Remember the longest so far, and compare using len().")

c.finish()
