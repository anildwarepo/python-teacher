"""SOLUTIONS: try every exercise yourself before you read this file!"""

import pandas as pd


# Exercise 1: the keys become the column names.
def make_table(names, points):
    return pd.DataFrame({"name": names, "points": points})


# Exercise 2: len(df) works too.
def count_rows(df):
    return df.shape[0]


# Exercise 3
def average_points(df):
    return df["points"].mean()


# Exercise 4: this changes every row at once.
def add_bonus(df):
    df["bonus"] = df["points"] * 2
    return df


# Exercise 5
def total_with_missing(df):
    return df["points"].fillna(0).sum()
