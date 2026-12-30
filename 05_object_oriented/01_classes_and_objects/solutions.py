"""SOLUTIONS: try every exercise yourself before you read this file!"""

# Exercises 1 and 2
class Book:
    def __init__(self, title, pages):
        self.title = title
        self.pages = pages

    def is_long(self):
        return self.pages > 300      # a comparison is already True or False


# Exercise 3
class Player:
    def __init__(self, name):
        self.name = name
        self.health = 100            # the same for everyone, so no parameter

    def take_damage(self, amount):
        self.health = max(0, self.health - amount)
        # Or: subtract, then  if self.health < 0: self.health = 0

    def is_alive(self):
        return self.health > 0


# Exercise 4: no parameters are needed except self.
class Counter:
    def __init__(self):
        self.count = 0

    def add(self):
        self.count += 1

    def reset(self):
        self.count = 0
