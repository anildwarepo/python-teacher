"""SOLUTIONS: try every exercise yourself before you read this file!"""

import csv


# Exercise 1
def read_names(path):
    with open(path, newline="", encoding="utf-8") as file:
        return [row["name"] for row in csv.DictReader(file)]


# Exercise 2: row["points"] is text, so convert it before adding.
def total_points(path):
    total = 0
    with open(path, newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            total += int(row["points"])
    return total


# Exercise 3
def points_by_name(path):
    points = {}
    with open(path, newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            points[row["name"]] = int(row["points"])
    return points


# Exercise 4: writeheader writes the headings, writerows writes everything else.
def save_players(path, players):
    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["name", "points"])
        writer.writeheader()
        writer.writerows(players)
