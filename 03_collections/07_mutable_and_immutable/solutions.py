"""SOLUTIONS: try every exercise yourself before you read this file!"""

import copy


# Exercise 1: + makes a new list. Copying first and then appending is fine too.
def with_item(items, item):
    return items + [item]


# Exercise 2: items = [] would only move our own label to a different list.
def empty_it(items):
    items.clear()


# Exercise 3: "is" compares identity, == compares contents.
def same_object(a, b):
    return a is b


# Exercise 4: a default value is made only once, when Python reads the def.
# So we use None, and make the list inside the function.
def join_team(player, team=None):
    if team is None:
        team = []
    team.append(player)
    return team


# Exercise 5: board.copy() isn't enough, because the rows would be shared.
def place(board, row, column, value):
    new_board = copy.deepcopy(board)
    new_board[row][column] = value
    return new_board
