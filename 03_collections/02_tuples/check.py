"""Run this file to check your answers in exercises.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from course_tools.checker import Checker, expect, printed_by  # noqa: E402,F401

PLAYERS = [("Ana", 12), ("Cy", 15), ("Ben", 9)]
c = Checker(__file__)
c.calls(1, "swap", [(((1, 2),), (2, 1)), ((("a", "b"),), ("b", "a"))], "Unpack it: first, second = pair")
c.calls(2, "total_and_average", [(([2, 4, 6],), (12, 4.0))], "return one, two   gives back a tuple.")
c.calls(3, "get_names", [((PLAYERS,), ["Ana", "Cy", "Ben"])], "for name, goals in players:")
c.calls(4, "top_scorer", [((PLAYERS,), "Cy"), (([("Zed", 0)],), "Zed")],
        "Remember the best goals AND the name that goes with it.")

c.finish()
