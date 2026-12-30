"""EXERCISES: write your answers in this file, save it, then run check.py.

Stuck? Re-read README.md, then look at the examples in lesson.py.
"""

import json


# Exercise 1: Turn JSON text into Python data and return it.
def parse(text):
    pass


# Exercise 2: Save data to the file as JSON, with an indent of 2.
def save(path, data):
    pass


# Exercise 3: Load a JSON file and return the data.
# If the file doesn't exist, return an empty dictionary {}.
def load(path):
    pass


# Exercise 4: text is JSON like {"players": [{"name": "Ana", "level": 5}, ...]}
# Return a list of the names of the players at level 5 or higher.
def experts(text):
    pass


# Exercise 5 (challenge): The file holds a dictionary of high scores, {"Ana": 50}.
# Save the new score only if it beats the old one, or if the name is new.
# Use your load and save functions.
def update_high_score(path, name, score):
    pass
