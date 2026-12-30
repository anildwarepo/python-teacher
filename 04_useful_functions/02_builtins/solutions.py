"""SOLUTIONS: try every exercise yourself before you read this file!"""

# Exercise 1
def spread(numbers):
    return max(numbers) - min(numbers)


# Exercise 2: enumerate saves us from counting by hand.
def number_names(names):
    lines = []
    for number, name in enumerate(names, start=1):
        lines.append(f"{number}. {name}")
    return lines


# Exercise 3
def pair_up(names, scores):
    return dict(zip(names, scores))


# Exercise 4
def distance(a, b):
    return abs(a - b)


# Exercise 5: zip puts each answer next to the correct one.
def count_matches(answers, correct):
    matches = 0
    for answer, right_answer in zip(answers, correct):
        if answer == right_answer:
            matches += 1
    return matches
