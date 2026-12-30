"""Run this file to check your answers in exercises.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from course_tools.checker import Checker, expect, printed_by  # noqa: E402,F401

c = Checker(__file__)
c.calls(1, "spread", [(([3, 10, 5],), 7), (([4],), 0)], "max minus min")
c.calls(2, "number_names", [((["Ana", "Ben"],), ["1. Ana", "2. Ben"])], "enumerate(names, start=1)")
c.calls(3, "pair_up", [((["Ana", "Ben"], [90, 85]), {"Ana": 90, "Ben": 85})], "dict() and zip() work together.")
c.calls(4, "distance", [((3, 10), 7), ((10, 3), 7), ((-2, 2), 4)], "abs() removes the minus sign.")
c.calls(5, "count_matches", [((["a", "b", "c"], ["a", "x", "c"]), 2), (([], []), 0)],
        "Loop over zip(answers, correct) and compare each pair.")

c.finish()
