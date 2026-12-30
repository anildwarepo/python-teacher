"""SOLUTIONS: try every exercise yourself before you read this file!"""

class PiggyBank:
    def __init__(self):
        self._coins = 0

    # Exercise 1: there is no setter, so nobody can change it from outside.
    @property
    def coins(self):
        return self._coins

    # Exercise 2: check first, then change.
    def add(self, amount):
        if amount <= 0:
            raise ValueError("amount must be positive")
        self._coins += amount

    # Exercise 3: remember the number BEFORE setting it to 0.
    def smash(self):
        coins = self._coins
        self._coins = 0
        return coins


class Student:
    def __init__(self, name):
        self.name = name
        self._grade = 0

    # Exercise 4: the property comes first, then its setter with the same name.
    @property
    def grade(self):
        return self._grade

    @grade.setter
    def grade(self, value):
        if not 0 <= value <= 100:
            raise ValueError("grade must be from 0 to 100")
        self._grade = value

    # Exercise 5: worked out from the grade, so it can never be out of date.
    @property
    def passed(self):
        return self._grade >= 50
