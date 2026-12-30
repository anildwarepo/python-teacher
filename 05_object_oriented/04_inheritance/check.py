"""Run this file to check your answers in exercises.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from course_tools.checker import Checker, expect, printed_by  # noqa: E402,F401

c = Checker(__file__)


def bicycle(student):
    expect("is Bicycle a child of Vehicle?", issubclass(student.Bicycle, student.Vehicle), True)
    expect('Bicycle("BMX").describe()', student.Bicycle("BMX").describe(), "BMX has 2 wheels")


def truck(student):
    expect("is Truck a child of Vehicle?", issubclass(student.Truck, student.Vehicle), True)
    big_red = student.Truck("Big Red", "sand")
    expect("truck.wheels", big_red.wheels, 6)
    expect("truck.cargo", big_red.cargo, "sand")


def describe(student):
    expect("truck.describe()", student.Truck("Big Red", "sand").describe(), "Big Red has 6 wheels and carries sand")


def garage(student):
    place = student.Garage()
    expect("total_wheels() when empty", place.total_wheels(), 0)
    place.add(student.Vehicle("Car", 4))
    place.add(student.Vehicle("Trike", 3))
    expect("number of vehicles", len(place.vehicles), 2)
    expect("total_wheels()", place.total_wheels(), 7)


c.custom(1, "Bicycle", bicycle, "class Bicycle(Vehicle): and super().__init__(name, 2)")
c.custom(2, "Truck", truck, "Call super().__init__, then set self.cargo.")
c.custom(3, "Truck.describe", describe, "super().describe() gives you the first half.")
c.custom(4, "Garage", garage, "Make an empty list in __init__, and add up vehicle.wheels.")

c.finish()
