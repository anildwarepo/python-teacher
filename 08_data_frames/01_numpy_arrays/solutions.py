"""SOLUTIONS: try every exercise yourself before you read this file!"""

import numpy as np


# Exercise 1: the same formula as for one number.
def to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32


# Exercise 2
def above_average(numbers):
    return numbers[numbers > numbers.mean()]


# Exercise 3: np.dot(prices, amounts) does the same thing.
def total_cost(prices, amounts):
    return (prices * amounts).sum()


# Exercise 4: axis=1 goes across each row.
def student_averages(grades):
    return grades.mean(axis=1)


# Exercise 5: np.maximum(numbers, 0) is a shorter way.
def remove_negatives(numbers):
    result = numbers.copy()
    result[result < 0] = 0
    return result
