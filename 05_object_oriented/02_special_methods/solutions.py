"""SOLUTIONS: try every exercise yourself before you read this file!"""

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    # Exercise 1: return the text, don't print it.
    def __str__(self):
        return f"({self.x}, {self.y})"

    # Exercise 2: self is the left side of ==, and other is the right side.
    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    # Exercise 3: make a NEW point, so that the originals don't change.
    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)


class Team:
    def __init__(self, name):
        self.name = name
        self.players = []

    def add(self, player):
        self.players.append(player)

    # Exercise 4: a list already knows its length, so ask the list.
    def __len__(self):
        return len(self.players)

    # Exercise 5
    def __str__(self):
        return f"{self.name}: {', '.join(self.players)}"
