"""EXERCISES: write your answers in this file, save it, then run check.py.

Stuck? Re-read README.md, then look at the examples in lesson.py.
"""

class Vehicle:
    def __init__(self, name, wheels):
        self.name = name
        self.wheels = wheels

    def describe(self):
        return f"{self.name} has {self.wheels} wheels"


# Exercise 1: Make Bicycle a child of Vehicle.
# Bicycle("BMX") should always have 2 wheels.
# Use super().__init__(...)
class Bicycle:
    def __init__(self, name):
        pass


# Exercise 2: Make Truck a child of Vehicle with 6 wheels, and store its cargo.
# Exercise 3: Override describe so that it ADDS to the parent's text:
#   "Big Red has 6 wheels and carries sand"
class Truck:
    def __init__(self, name, cargo):
        pass

    def describe(self):
        pass


# Exercise 4 (challenge): "has a". A Garage has a list called vehicles.
#   add(vehicle)     adds one to the list
#   total_wheels()   returns the number of wheels on all of them together
class Garage:
    pass
