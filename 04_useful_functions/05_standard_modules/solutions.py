"""SOLUTIONS: try every exercise yourself before you read this file!"""

import math
import random
from collections import Counter


# Exercise 1: this is Pythagoras. math.hypot(a, b) does it in one step.
def longest_side(a, b):
    return math.sqrt(a ** 2 + b ** 2)


# Exercise 2: randint includes both 1 and 6.
def roll_dice(count):
    return [random.randint(1, 6) for _ in range(count)]


# Exercise 3: [0] is the first tuple in the list, and the next [0] is its item.
def favourite(votes):
    return Counter(votes).most_common(1)[0][0]


# Exercise 4: subtracting dates gives a timedelta, which has .days
def days_between(start, end):
    return (end - start).days


# Exercise 5: for real passwords, use the secrets module instead of random.
# It is designed so that nobody can predict the result.
def make_password(length):
    characters = "abcdefghijklmnopqrstuvwxyz0123456789"
    password = ""
    for _ in range(length):
        password += random.choice(characters)
    return password
