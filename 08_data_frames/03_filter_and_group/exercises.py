"""EXERCISES: write your answers in this file, save it, then run check.py.

Stuck? Re-read README.md, then look at the examples in lesson.py.
"""

import pandas as pd

# df has the columns: name, sport, points


# Exercise 1: Return only the rows where the sport matches.
def in_sport(df, sport):
    pass


# Exercise 2: Return a list of the names of the n athletes with the most points,
# highest first. Hint: end with .tolist()
def top_names(df, n):
    pass


# Exercise 3: Return the total points for each sport.
def points_per_sport(df):
    pass


# Exercise 4: Return the rows for this sport where points is at least minimum.
# You need & and brackets.
def strong_players(df, sport, minimum):
    pass


# Exercise 5 (challenge): Return the name of the sport with the highest
# AVERAGE points. Hint: .idxmax() gives the label of the biggest value.
def best_sport(df):
    pass
