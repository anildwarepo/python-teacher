"""SOLUTIONS: try every exercise yourself before you read this file!"""

from enum import Enum


# Exercise 1: Enum goes in the brackets, because Color inherits from it.
class Color(Enum):
    RED = 1
    GREEN = 2
    BLUE = 3


class Direction(Enum):
    NORTH = "up"
    SOUTH = "down"
    EAST = "right"
    WEST = "left"


# Exercise 2: a dictionary is tidier than four ifs, but ifs are fine too.
def opposite(direction):
    opposites = {
        Direction.NORTH: Direction.SOUTH,
        Direction.SOUTH: Direction.NORTH,
        Direction.EAST: Direction.WEST,
        Direction.WEST: Direction.EAST,
    }
    return opposites[direction]


# Exercise 3: looping over the class gives you each member.
def direction_names():
    return [direction.name for direction in Direction]


# Exercise 4: tidy the text first. Square brackets look up by name.
def read_direction(text):
    try:
        return Direction[text.strip().upper()]
    except KeyError:
        return None
