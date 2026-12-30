"""Run this file to check your answers in exercises.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from course_tools.checker import Checker, expect, printed_by  # noqa: E402,F401

c = Checker(__file__)
c.calls(1, "count_unique", [(([1, 1, 2],), 2), (([],), 0)], "len() works on sets.")
c.calls(2, "in_both", [((["a", "b"], ["b", "c"]), {"b"}), ((["a"], ["b"]), set())], "Turn both into sets and use &")
c.calls(3, "has_duplicates", [(([1, 2, 1],), True), (([1, 2],), False)], "Is the set shorter than the list?")
c.calls(4, "missing_guests", [((["Cy", "Ana", "Ben"], ["Ben"]), ["Ana", "Cy"])], "Use - and then sorted()")
c.calls(5, "uses_every_letter", [(("The quick brown fox jumps over the lazy dog",), True), (("Hello",), False)],
        "Use .lower(), then take your letters away from the alphabet.")

c.finish()
