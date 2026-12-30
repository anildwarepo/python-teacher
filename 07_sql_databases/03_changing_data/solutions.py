"""SOLUTIONS: try every exercise yourself before you read this file!"""

# Exercise 1: lastrowid is the id SQLite chose for the new row.
def add_player(db, name):
    with db:
        cursor = db.execute("INSERT INTO players (name, coins) VALUES (?, 0)", (name,))
    return cursor.lastrowid


# Exercise 2: the values go in the same order as the ? marks.
def set_coins(db, player_id, coins):
    with db:
        db.execute("UPDATE players SET coins = ? WHERE id = ?", (coins, player_id))


# Exercise 3: without WHERE, this would delete everyone!
def delete_player(db, player_id):
    with db:
        db.execute("DELETE FROM players WHERE id = ?", (player_id,))


# Exercise 4: this time we really do want every row, so there is no WHERE.
def give_everyone(db, extra):
    with db:
        db.execute("UPDATE players SET coins = coins + ?", (extra,))


# Exercise 5
def remove_poor_players(db, minimum):
    with db:
        cursor = db.execute("DELETE FROM players WHERE coins < ?", (minimum,))
    return cursor.rowcount
