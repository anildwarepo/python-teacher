"""Run this file to check your answers in exercises.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from course_tools.checker import Checker, expect, printed_by  # noqa: E402,F401

c = Checker(__file__)


def equal(student):
    Point = student.Point
    expect("Point(1, 2) == Point(1, 2)", Point(1, 2) == Point(1, 2), True)
    expect("Point(1, 2) == Point(1, 9)", Point(1, 2) == Point(1, 9), False)


def add(student):
    first = student.Point(1, 2)
    total = first + student.Point(10, 20)
    expect("(x, y) of the new point", (total.x, total.y), (11, 22))
    expect("(x, y) of the first point afterwards", (first.x, first.y), (1, 2))


def team(student):
    hawks = student.Team("Hawks")
    hawks.add("Ana")
    hawks.add("Ben")
    return hawks


c.custom(1, "str(point)", lambda s: expect("str(Point(3, 4))", str(s.Point(3, 4)), "(3, 4)"),
         "Add def __str__(self): and return an f-string.")
c.custom(2, "point == point", equal, "Add def __eq__(self, other): and compare x AND y.")
c.custom(3, "point + point", add, "Add def __add__(self, other): and return Point(..., ...)")
c.custom(4, "len(team)", lambda s: expect("len(team)", len(team(s)), 2), "Add def __len__(self):")
c.custom(5, "str(team)", lambda s: expect("str(team)", str(team(s)), "Hawks: Ana, Ben"),
         'Add def __str__(self): and use ", ".join(self.players)')

c.finish()
