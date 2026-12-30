"""EXERCISES: write your answers in this file, save it, then run check.py.

Stuck? Re-read README.md, then look at the examples in lesson.py.
"""

# The players table has the columns: id, name, coins
# Remember to use ? marks and to commit (or use "with db:").


# Exercise 1: Add a player with this name and 0 coins. Return the new id.
def add_player(db, name):
    pass


# Exercise 2: Set the coins of the player with this id.
def set_coins(db, player_id, coins):
    pass


# Exercise 3: Delete the player with this id.
def delete_player(db, player_id):
    pass


# Exercise 4: Give EVERY player some extra coins, on top of what they have.
# Hint: SQL can do maths: SET coins = coins + ?
def give_everyone(db, extra):
    pass


# Exercise 5 (challenge): Delete all the players who have fewer coins than minimum.
# Return how many were deleted.
def remove_poor_players(db, minimum):
    pass
