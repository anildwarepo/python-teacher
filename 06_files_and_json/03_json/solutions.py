"""SOLUTIONS: try every exercise yourself before you read this file!"""

import json


# Exercise 1: loads, with an s, because it's a string.
def parse(text):
    return json.loads(text)


# Exercise 2: dump, without an s, because it's a file.
def save(path, data):
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)


# Exercise 3
def load(path):
    try:
        with open(path, encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}


# Exercise 4: once it's loaded, it's just a dictionary holding a list.
def experts(text):
    data = json.loads(text)
    return [player["name"] for player in data["players"] if player["level"] >= 5]


# Exercise 5: load, change, save. Many programs work exactly like this.
def update_high_score(path, name, score):
    scores = load(path)
    if name not in scores or score > scores[name]:
        scores[name] = score
        save(path, scores)
