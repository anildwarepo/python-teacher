"""SOLUTIONS: try every exercise yourself before you read this file!"""

# Exercise 1: float is a function, so map can use it directly.
def to_floats(prices):
    return list(map(float, prices))


# Exercise 2
def only_positive(numbers):
    return list(filter(lambda number: number > 0, numbers))


# Exercise 3: we store it only for practice. Normally you would use def here.
triple = lambda number: number * 3


# Exercise 4: [function(item) for item in items] is just as good.
def do_to_all(function, items):
    return list(map(function, items))


# Exercise 5: the new function remembers n, even after make_multiplier ends.
# This is called a closure.
def make_multiplier(n):
    return lambda number: number * n
