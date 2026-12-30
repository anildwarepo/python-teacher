"""SOLUTIONS: try every exercise yourself before you read this file!"""

# Exercise 1
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return 0


# Exercise 2: int("hello") raises a ValueError.
def read_score(text):
    try:
        return int(text)
    except ValueError:
        return -1


# Exercise 3: raise stops the function, so return only runs for good ages.
def check_age(age):
    if age < 0:
        raise ValueError("age can't be negative")
    return age


# Exercise 4
# Bug 1: total = 0 was inside the loop, so it was reset every time.
# Bug 2: it always divided by 2, not by how many numbers there are.
def broken_average(numbers):
    total = 0
    for number in numbers:
        total += number
    return total / len(numbers)


# Exercise 5
# Bug 1: < should be >
# Bug 2: starting at 0 is wrong if every number is negative.
#        Start with the first real number instead.
def broken_biggest(numbers):
    biggest = numbers[0]
    for number in numbers:
        if number > biggest:
            biggest = number
    return biggest
