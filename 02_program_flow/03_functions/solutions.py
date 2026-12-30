"""SOLUTIONS: try every exercise yourself before you read this file!"""

# Exercise 1: Python divides before it adds, so without brackets
# only c would be divided by 3.
def average(a, b, c):
    return (a + b + c) / 3


# Exercise 2
def rectangle_area(width, height):
    return width * height


# Exercise 3: greeting="Welcome" is used when the caller doesn't give one.
def welcome(name, greeting="Welcome"):
    return f"{greeting}, {name}!"


# Exercise 4: find the discount, then take it away. Small steps are easy to check.
def sale_price(price, percent_off):
    discount = price * percent_off / 100
    return price - discount


# Exercise 5: once a function returns, the lines below it don't run.
def count_things(number, word):
    if number == 1:
        return f"1 {word}"
    return f"{number} {word}s"
