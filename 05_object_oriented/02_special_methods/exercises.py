"""EXERCISES: write your answers in this file, save it, then run check.py.

Stuck? Re-read README.md, then look at the examples in lesson.py.
"""

# Finish the Point class. A point has an x and a y.
# You need to add the special methods yourself.
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    # Exercise 1: str(Point(3, 4)) should be "(3, 4)"

    # Exercise 2: Two points are equal if both x and y are the same.

    # Exercise 3: Point(1, 2) + Point(10, 20) should make a new Point(11, 22)


# Finish the Team class.
class Team:
    def __init__(self, name):
        self.name = name
        self.players = []

    def add(self, player):
        self.players.append(player)

    # Exercise 4: len(team) should be the number of players.

    # Exercise 5: str(team) should look like "Hawks: Ana, Ben"
    # Hint: ", ".join(list_of_names) glues names together.
