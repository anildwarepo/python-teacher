"""SOLUTIONS: try every exercise yourself before you read this file!"""

from abc import ABC, abstractmethod


class Employee(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def pay(self):
        ...


# Exercise 1
class HourlyWorker(Employee):
    def __init__(self, name, hours, rate):
        super().__init__(name)
        self.hours = hours
        self.rate = rate

    def pay(self):
        return self.hours * self.rate


# Exercise 2: the same method name, but a different calculation.
class Manager(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name)
        self.salary = salary
        self.bonus = bonus

    def pay(self):
        return self.salary + self.bonus


# Exercise 3: this will work for any new kind of employee too.
def total_pay(employees):
    return sum(employee.pay() for employee in employees)


# Exercise 4: max compares using pay(), but gives back the whole employee.
def highest_paid(employees):
    return max(employees, key=lambda employee: employee.pay()).name
