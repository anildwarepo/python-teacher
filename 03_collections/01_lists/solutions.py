"""SOLUTIONS: try every exercise yourself before you read this file!"""

# Exercise 1
def ends(items):
    return [items[0], items[-1]]


# Exercise 2: deal with the special case first.
def average(numbers):
    if len(numbers) == 0:
        return 0
    return sum(numbers) / len(numbers)


# Exercise 3: start empty, and append the ones we want.
def only_even(numbers):
    evens = []
    for number in numbers:
        if number % 2 == 0:
            evens.append(number)
    return evens


# Exercise 4
def double_all(numbers):
    doubled = []
    for number in numbers:
        doubled.append(number * 2)
    return doubled


# Exercise 5: > (not >=) keeps the first word when there is a tie.
def longest_word(words):
    longest = words[0]
    for word in words:
        if len(word) > len(longest):
            longest = word
    return longest
