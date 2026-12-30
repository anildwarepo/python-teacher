"""EXERCISES: write your answers in this file, save it, then run check.py.

Stuck? Re-read README.md, then look at the examples in lesson.py.
"""

from abc import ABC, abstractmethod


class Employee(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def pay(self):
        ...


# Exercise 1: HourlyWorker is an Employee, paid hours times rate.
# HourlyWorker("Ana", 10, 15).pay() returns 150
class HourlyWorker:
    pass


# Exercise 2: Manager is an Employee, paid a fixed salary plus a bonus.
# Manager("Ben", 1000, 200).pay() returns 1200
class Manager:
    pass


# Exercise 3: Return the total pay of a list of employees.
# Don't check what type they are!
def total_pay(employees):
    pass


# Exercise 4 (challenge): Return the NAME of the employee who is paid the most.
def highest_paid(employees):
    pass
