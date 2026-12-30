"""Run this file to check your answers in exercises.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from course_tools.checker import Checker, expect, printed_by  # noqa: E402,F401

c = Checker(__file__, needs=["numpy"])
import numpy as np  # noqa: E402

array = np.array
c.calls(1, "to_fahrenheit", [((array([0, 100, 20]),), [32.0, 212.0, 68.0])], "Write the formula as if it were one number.")
c.calls(2, "above_average", [((array([1, 2, 9]),), [9]), ((array([10, 20]),), [20])], "numbers[numbers > ...]")
c.calls(3, "total_cost", [((array([2, 5]), array([3, 1])), 11)], "Multiply the arrays, then .sum()")
c.calls(4, "student_averages", [((array([[90, 80], [60, 70]]),), [85.0, 65.0])], "Is it axis=0 or axis=1?")


def negatives(student):
    numbers = array([3, -1, -5, 2])
    expect("remove_negatives(array([3, -1, -5, 2]))", student.remove_negatives(numbers), [3, 0, 0, 2])
    expect("the original array afterwards", numbers.tolist(), [3, -1, -5, 2])


c.custom(5, "remove_negatives", negatives, "result = numbers.copy() and then result[result < 0] = 0")

c.finish()
