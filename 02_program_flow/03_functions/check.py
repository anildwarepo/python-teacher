"""Run this file to check your answers in exercises.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from course_tools.checker import Checker, expect, printed_by  # noqa: E402,F401

c = Checker(__file__)
c.calls(1, "average", [((80, 90, 100), 90.0), ((1, 2, 4), 7 / 3)],
        "Which happens first, + or / ?")
c.calls(2, "rectangle_area", [((3, 4), 12), ((2.5, 2), 5.0)], "width times height")
c.calls(3, "welcome", [(("Ali",), "Welcome, Ali!"), (("Ali", "Goodbye"), "Goodbye, Ali!")],
        'Add a second parameter with a default: greeting="Welcome"')
c.calls(4, "sale_price", [((50, 20), 40.0), ((80, 0), 80.0), ((10, 50), 5.0)],
        "First work out how much money the discount is.")
c.calls(5, "count_things", [((1, "apple"), "1 apple"), ((3, "apple"), "3 apples"), ((0, "dog"), "0 dogs")],
        "Use an if for the special case of 1.")

c.finish()
