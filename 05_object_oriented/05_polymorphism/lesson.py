"""LESSON 5.5: Polymorphism"""

import math
from abc import ABC, abstractmethod


class Shape(ABC):
    """Every shape must have an area method."""

    @abstractmethod
    def area(self):
        ...

    def describe(self):
        # This works for every child, even ones that don't exist yet.
        return f"{type(self).__name__} with area {self.area():.1f}"


class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side ** 2


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2


shapes = [Square(4), Circle(3), Square(1.5)]
for shape in shapes:
    print(shape.describe())          # same message, different answers
print("Total area:", round(sum(shape.area() for shape in shapes), 1))
print("Biggest:", max(shapes, key=lambda shape: shape.area()).describe())

# --- You can't make a plain Shape ---
try:
    Shape()
except TypeError as error:
    print("Not allowed:", error)


# --- Duck typing: no shared parent needed ---
# "If it quacks like a duck, treat it like a duck."
class Dog:
    def speak(self):
        return "Woof"


class Robot:
    def speak(self):
        return "Beep"


for thing in [Dog(), Robot()]:
    print(thing.speak())

# You have used polymorphism all along: + adds numbers but joins strings.
print(2 + 3, "2" + "3", [2] + [3])

# TRY IT 1: add a Triangle(base, height) and put it in shapes.
# TRY IT 2: make a shape without an area method. What happens?
# TRY IT 3: add a Cat with speak to the last loop.
