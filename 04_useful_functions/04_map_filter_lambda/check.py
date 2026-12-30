"""Run this file to check your answers in exercises.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from course_tools.checker import Checker, expect, printed_by  # noqa: E402,F401

c = Checker(__file__)
c.calls(1, "to_floats", [((["1.5", "2"],), [1.5, 2.0])], "list(map(float, ...))")
c.calls(2, "only_positive", [(([-1, 5, 0, 3],), [5, 3])], "Is 0 above zero? Did you use list()?")
c.calls(3, "triple", [((4,), 12), ((0,), 0)], "triple = lambda number: ...")
c.calls(4, "do_to_all", [((len, ["hi", "hello"]), [2, 5]), ((abs, [-1, 2]), [1, 2])], "Pass function to map.")


def multiplier(student):
    by_five = student.make_multiplier(5)
    if not callable(by_five):
        expect("make_multiplier(5)", by_five, "a function")
    expect("make_multiplier(5)(3)", by_five(3), 15)
    expect("make_multiplier(2)(3)", student.make_multiplier(2)(3), 6)


c.custom(5, "make_multiplier", multiplier, "Return a lambda that uses n.")

c.finish()
