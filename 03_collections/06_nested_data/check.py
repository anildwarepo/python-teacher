"""Run this file to check your answers in exercises.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from course_tools.checker import Checker, expect, printed_by  # noqa: E402,F401

def class_data():
    return [{"name": "Ana", "grades": [90, 80]}, {"name": "Ben", "grades": [60, 70]}]


c = Checker(__file__)
c.calls(1, "all_names", [((class_data(),), ["Ana", "Ben"])], 'Collect student["name"] in a new list.')
c.calls(2, "average_for", [((class_data(), "Ben"), 65.0), ((class_data(), "Zoe"), None)],
        "Find the right student with an if inside the loop.")


def adding(student):
    data = class_data()
    student.add_grade(data, "Ana", 100)
    expect("Ana's grades after add_grade", data[0]["grades"], [90, 80, 100])
    expect("Ben's grades after add_grade", data[1]["grades"], [60, 70])


c.custom(3, "add_grade", adding, 'student["grades"] is a list, so you can append to it.')
c.calls(4, "best_grades", [((class_data(),), {"Ana": 90, "Ben": 70})], "max() finds the biggest in a list.")
c.calls(5, "inventory_value",
        [(({"sword": {"price": 50, "count": 2}, "potion": {"price": 5, "count": 10}},), 150), (({},), 0)],
        "Loop over inventory.values(). Each one is a dictionary.")

c.finish()
