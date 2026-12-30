"""Run this file to check your answers in exercises.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from course_tools.checker import Checker, expect, printed_by  # noqa: E402,F401

c = Checker(__file__)


class Fake:
    """A new kind of employee that the student has never seen."""

    def __init__(self, name, amount):
        self.name = name
        self.amount = amount

    def pay(self):
        return self.amount


STAFF = [Fake("Ana", 100), Fake("Ben", 300), Fake("Cy", 50)]


def worker(student):
    expect("is it a child of Employee?", issubclass(student.HourlyWorker, student.Employee), True)
    ana = student.HourlyWorker("Ana", 10, 15)
    expect("name", ana.name, "Ana")
    expect("pay()", ana.pay(), 150)


def manager(student):
    expect("is it a child of Employee?", issubclass(student.Manager, student.Employee), True)
    ben = student.Manager("Ben", 1000, 200)
    expect("name", ben.name, "Ben")
    expect("pay()", ben.pay(), 1200)


c.custom(1, "HourlyWorker", worker, "class HourlyWorker(Employee): with __init__ and pay")
c.custom(2, "Manager", manager, "Like HourlyWorker, but with salary and bonus.")
c.custom(3, "total_pay", lambda s: expect("total pay", s.total_pay(STAFF), 450), "Call .pay() on each one and add them up.")
c.custom(4, "highest_paid", lambda s: expect("highest paid", s.highest_paid(STAFF), "Ben"),
         "max() with a key gives you the employee. Then use .name")

c.finish()
