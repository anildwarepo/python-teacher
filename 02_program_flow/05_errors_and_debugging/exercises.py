"""EXERCISES: write your answers in this file, save it, then run check.py.

Stuck? Re-read README.md, then look at the examples in lesson.py.
"""

# Exercise 1: Return a / b, but return 0 if b is zero.
# Use try and except ZeroDivisionError.
def safe_divide(a, b):
    pass


# Exercise 2: Return text as an int. If it isn't a whole number, return -1.
def read_score(text):
    pass


# Exercise 3: Return age, but raise a ValueError if it is negative.
def check_age(age):
    pass


# Exercise 4: FIX THE BUGS! This should return the average of a list of numbers.
# It has two bugs. Add prints to find them.
def broken_average(numbers):
    for number in numbers:
        total = 0
        total += number
    return total / 2


# Exercise 5: FIX THE BUGS! This should return the biggest number in the list.
# Hint: try it with only negative numbers, such as [-5, -2, -9].
def broken_biggest(numbers):
    biggest = 0
    for number in numbers:
        if number < biggest:
            biggest = number
    return biggest
