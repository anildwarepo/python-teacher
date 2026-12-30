"""SOLUTIONS: try every exercise yourself before you read this file!"""

# Exercise 1: "name" in quotes is the key. name without quotes is the variable.
def make_person(name, age):
    return {"name": name, "age": age}


# Exercise 2: get with a default avoids a KeyError.
def get_price(menu, food):
    return menu.get(food, 0)


# Exercise 3
def order_total(menu, order):
    total = 0
    for food in order:
        total += get_price(menu, food)
    return total


# Exercise 4: get(word, 0) is 0 the first time we see a word.
def count_words(words):
    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return counts


# Exercise 5
def flip(dictionary):
    flipped = {}
    for key, value in dictionary.items():
        flipped[value] = key
    return flipped
