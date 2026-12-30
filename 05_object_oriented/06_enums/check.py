"""Run this file to check your answers in exercises.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from course_tools.checker import Checker, expect, printed_by  # noqa: E402,F401

from enum import Enum

c = Checker(__file__)


def color(student):
    expect("is Color an Enum?", issubclass(student.Color, Enum), True)
    members = {member.name: member.value for member in student.Color}
    expect("the members of Color", members, {"RED": 1, "GREEN": 2, "BLUE": 3})


def opposite(student):
    D = student.Direction
    for start, end in [(D.NORTH, D.SOUTH), (D.SOUTH, D.NORTH), (D.EAST, D.WEST), (D.WEST, D.EAST)]:
        expect(f"opposite({start})", student.opposite(start), end)


def read(student):
    for text in ("north", " North "):
        expect(f"read_direction({text!r})", student.read_direction(text), student.Direction.NORTH)
    expect("read_direction('banana')", student.read_direction("banana"), None)


c.custom(1, "Color", color, "class Color(Enum): and one line for each color.")
c.custom(2, "opposite", opposite, "Return a Direction, such as Direction.SOUTH, not a string.")
c.calls(3, "direction_names", [((), ["NORTH", "SOUTH", "EAST", "WEST"])], "for direction in Direction: and use .name")
c.custom(4, "read_direction", read, "Direction[...] finds by name. Tidy the text with .strip() and .upper() first.")

c.finish()
