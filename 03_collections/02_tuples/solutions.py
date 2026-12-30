"""SOLUTIONS: try every exercise yourself before you read this file!"""

# Exercise 1: unpack, then build a new tuple in the other order.
def swap(pair):
    first, second = pair
    return second, first


# Exercise 2: the comma makes the tuple. Brackets are optional here.
def total_and_average(numbers):
    total = sum(numbers)
    return total, total / len(numbers)


# Exercise 3
def get_names(players):
    names = []
    for name, goals in players:
        names.append(name)
    return names


# Exercise 4: remember two things, the best name and the best goals.
def top_scorer(players):
    best_name, best_goals = players[0]
    for name, goals in players:
        if goals > best_goals:
            best_name = name
            best_goals = goals
    return best_name
