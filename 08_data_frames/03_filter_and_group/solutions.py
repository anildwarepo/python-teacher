"""SOLUTIONS: try every exercise yourself before you read this file!"""

import pandas as pd


# Exercise 1
def in_sport(df, sport):
    return df[df["sport"] == sport]


# Exercise 2: sort, take the first n rows, choose a column, make a list.
def top_names(df, n):
    ranked = df.sort_values("points", ascending=False)
    return ranked.head(n)["name"].tolist()


# Exercise 3: "for each sport, take the points and add them up."
def points_per_sport(df):
    return df.groupby("sport")["points"].sum()


# Exercise 4: each condition needs its own brackets.
def strong_players(df, sport, minimum):
    return df[(df["sport"] == sport) & (df["points"] >= minimum)]


# Exercise 5: after groupby, the sport names are the labels.
def best_sport(df):
    return df.groupby("sport")["points"].mean().idxmax()
