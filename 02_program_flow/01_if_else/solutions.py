"""SOLUTIONS: try every exercise yourself before you read this file!"""

# Exercise 1
def result(score):
    if score >= 50:
        return "pass"
    else:
        return "fail"


# Exercise 2: no remainder means even.
def even_or_odd(number):
    if number % 2 == 0:
        return "even"
    return "odd"      # we only get here if the if was False


# Exercise 3: when we reach elif, we already know that age is 5 or more.
def ticket_price(age):
    if age < 5:
        return 0
    elif age < 18:
        return 8
    else:
        return 12


# Exercise 4
def bigger(a, b):
    if a > b:
        return a
    return b


# Exercise 5: "both" must come first. Otherwise 15 would stop at "Fizz".
def fizzbuzz(number):
    if number % 3 == 0 and number % 5 == 0:
        return "FizzBuzz"
    elif number % 3 == 0:
        return "Fizz"
    elif number % 5 == 0:
        return "Buzz"
    return number
