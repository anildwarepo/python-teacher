"""SOLUTIONS: try every exercise yourself before you read this file!"""

# Exercise 1
def add_one(numbers):
    return [number + 1 for number in numbers]


# Exercise 2: the first "word" is what we keep, unchanged.
def starting_with(words, letter):
    return [word for word in words if word.startswith(letter)]


# Exercise 3
def word_lengths(words):
    return [len(word) for word in words]


# Exercise 4: curly brackets and a colon make a dictionary.
def square_table(n):
    return {number: number ** 2 for number in range(1, n + 1)}


# Exercise 5: change on the left, filter on the right.
def can_afford(items, budget):
    return [item["name"].upper() for item in items if item["price"] <= budget]
