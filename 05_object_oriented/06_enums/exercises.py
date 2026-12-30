"""EXERCISES: write your answers in this file, save it, then run check.py.

Stuck? Re-read README.md, then look at the examples in lesson.py.
"""

from enum import Enum


# Exercise 1: Make Color an Enum with RED = 1, GREEN = 2 and BLUE = 3.
# (Delete the pass.)
class Color:
    pass


# Exercises 2 to 4 use this enum. Don't change it.
class Direction(Enum):
    NORTH = "up"
    SOUTH = "down"
    EAST = "right"
    WEST = "left"


# Exercise 2: Return the opposite Direction.
# Example: opposite(Direction.NORTH) returns Direction.SOUTH
def opposite(direction):
    pass


# Exercise 3: Return a list of the names of every Direction:
# ["NORTH", "SOUTH", "EAST", "WEST"]. Use a loop or a comprehension.
def direction_names():
    pass


# Exercise 4 (challenge): Turn what a player typed into a Direction.
#   read_direction("north") and read_direction(" North ") return Direction.NORTH
#   read_direction("banana") returns None
def read_direction(text):
    pass
