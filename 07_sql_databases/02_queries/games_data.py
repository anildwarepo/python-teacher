"""Makes a practice database of games. The lesson and the checker both use it."""

import sqlite3

GAMES = [
    ("Star Miner", "action", 30, 4.5),
    ("Word Maze", "puzzle", 10, 4.0),
    ("Moon Farm", "sim", 25, 4.8),
    ("Block Drop", "puzzle", 5, 3.5),
    ("Sword Saga", "action", 60, 4.9),
    ("Mini Metro City", "sim", 15, 4.2),
]


def make_database():
    """Return a connection to a new database that lives only in memory."""
    connection = sqlite3.connect(":memory:")      # no file, gone when we finish
    connection.execute("""
        CREATE TABLE games (
            id INTEGER PRIMARY KEY,
            title TEXT,
            genre TEXT,
            price REAL,
            rating REAL
        )
    """)
    connection.executemany(
        "INSERT INTO games (title, genre, price, rating) VALUES (?, ?, ?, ?)", GAMES
    )
    connection.commit()
    return connection
