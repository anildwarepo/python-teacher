"""EXERCISES: write your answers in this file, save it, then run check.py.

Stuck? Re-read README.md, then look at the examples in lesson.py.
"""

# Finish the PiggyBank class.
class PiggyBank:
    def __init__(self):
        self._coins = 0

    # Exercise 1: Make a read-only property called coins that returns self._coins

    # Exercise 2: Add coins. Raise a ValueError if amount is 0 or less.
    def add(self, amount):
        pass

    # Exercise 3: Take out ALL the coins. Return how many there were,
    # and leave the bank empty.
    def smash(self):
        pass


# Finish the Student class.
class Student:
    def __init__(self, name):
        self.name = name
        self._grade = 0

    # Exercise 4 (challenge): Make a property called grade, with a setter.
    # The setter must raise a ValueError unless the grade is from 0 to 100.

    # Exercise 5: Make a read-only property called passed.
    # It is True when the grade is 50 or more.
