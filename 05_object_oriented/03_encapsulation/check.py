"""Run this file to check your answers in exercises.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from course_tools.checker import Checker, expect, printed_by  # noqa: E402,F401

c = Checker(__file__)


def coins(student):
    bank = student.PiggyBank()
    expect("bank.coins", bank.coins, 0)
    try:
        bank.coins = 99
    except AttributeError:
        return
    expect("bank.coins = 99", "allowed", "an AttributeError")


def add(student):
    bank = student.PiggyBank()
    bank.add(5)
    bank.add(2)
    expect("coins after add(5) and add(2)", bank._coins, 7)
    for bad in (0, -3):
        try:
            bank.add(bad)
        except ValueError:
            continue
        expect(f"add({bad})", "no error", "a ValueError")


def smash(student):
    bank = student.PiggyBank()
    bank._coins = 12
    expect("smash()", bank.smash(), 12)
    expect("coins after smash()", bank._coins, 0)


def grade(student):
    ana = student.Student("Ana")
    ana.grade = 88
    expect("student.grade", ana.grade, 88)
    for bad in (-1, 101):
        try:
            ana.grade = bad
        except ValueError:
            continue
        expect(f"student.grade = {bad}", "no error", "a ValueError")
    expect("grade after refused changes", ana.grade, 88)


def passed(student):
    ana = student.Student("Ana")
    ana._grade = 50
    expect("passed with a grade of 50", ana.passed, True)
    ana._grade = 49
    expect("passed with a grade of 49", ana.passed, False)


c.custom(1, "coins", coins, "Write @property above def coins(self):")
c.custom(2, "add", add, "Raise the ValueError before you change self._coins.")
c.custom(3, "smash", smash, "Save the old number in a variable first.")
c.custom(4, "grade", grade, "You need @property and then @grade.setter")
c.custom(5, "passed", passed, "Another @property. Return a comparison.")

c.finish()
