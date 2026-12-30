"""Run this file to check your answers in exercises.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from course_tools.checker import Checker, expect, printed_by  # noqa: E402,F401

c = Checker(__file__)


def new_list(student):
    items = [1, 2]
    expect("with_item([1, 2], 3)", student.with_item(items, 3), [1, 2, 3])
    expect("the original list afterwards", items, [1, 2])


def empty(student):
    items = [1, 2]
    student.empty_it(items)
    expect("the list after empty_it", items, [])


def same_one(student):
    a = [1]
    expect("same_object(a, a)", student.same_object(a, a), True)
    expect("same_object([1], [1])", student.same_object(a, [1]), False)


def team(student):
    expect('join_team("Ana")', list(student.join_team("Ana")), ["Ana"])
    expect('then join_team("Ben")', list(student.join_team("Ben")), ["Ben"])
    expect('join_team("Cy", ["Dee"])', student.join_team("Cy", ["Dee"]), ["Dee", "Cy"])


def board(student):
    original = [[0, 0], [0, 0]]
    expect("place(board, 0, 1, 5)", student.place(original, 0, 1, 5), [[0, 5], [0, 0]])
    expect("the original board afterwards", original, [[0, 0], [0, 0]])


c.custom(1, "with_item", new_list, "append changes the list. What makes a new one?")
c.custom(2, "empty_it", empty, "items = [] only moves the label. Which method empties a list?")
c.custom(3, "same_object", same_one, "== compares contents. What compares the objects themselves?")
c.custom(4, "join_team", team, "Use team=None, and make the list inside the function.")
c.custom(5, "place", board, "Are the rows shared? import copy and use copy.deepcopy")

c.finish()
