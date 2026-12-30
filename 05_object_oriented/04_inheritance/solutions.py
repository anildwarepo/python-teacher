"""SOLUTIONS: try every exercise yourself before you read this file!"""

class Vehicle:
    def __init__(self, name, wheels):
        self.name = name
        self.wheels = wheels

    def describe(self):
        return f"{self.name} has {self.wheels} wheels"


# Exercise 1: the parent goes in brackets. We fill in the 2 ourselves.
class Bicycle(Vehicle):
    def __init__(self, name):
        super().__init__(name, 2)


# Exercises 2 and 3: super().describe() saves us from repeating the sentence.
class Truck(Vehicle):
    def __init__(self, name, cargo):
        super().__init__(name, 6)
        self.cargo = cargo

    def describe(self):
        return super().describe() + f" and carries {self.cargo}"


# Exercise 4: a garage is not a vehicle. It HAS vehicles, so we don't inherit.
class Garage:
    def __init__(self):
        self.vehicles = []

    def add(self, vehicle):
        self.vehicles.append(vehicle)

    def total_wheels(self):
        return sum(vehicle.wheels for vehicle in self.vehicles)
