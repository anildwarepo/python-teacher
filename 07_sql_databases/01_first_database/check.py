"""Run this file to check your answers in exercises.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from course_tools.checker import Checker, expect, printed_by  # noqa: E402,F401

import sqlite3

c = Checker(__file__)


def database(rows=()):
    """Return a new practice database that only exists in memory."""
    connection = sqlite3.connect(":memory:")
    connection.execute("CREATE TABLE pets (id INTEGER PRIMARY KEY, name TEXT, animal TEXT)")
    connection.executemany("INSERT INTO pets (name, animal) VALUES (?, ?)", rows)
    connection.commit()
    return connection


PETS = [("Rex", "dog"), ("Tom", "cat")]


def saved(connection):
    connection.rollback()       # throws away anything that wasn't committed
    return connection.execute("SELECT name, animal FROM pets").fetchall()


def create(student):
    connection = sqlite3.connect(":memory:")
    student.create_table(connection)
    columns = [row[1] for row in connection.execute("PRAGMA table_info(pets)")]
    expect("the columns in pets", columns, ["id", "name", "animal"])


def add(student):
    connection = database()
    student.add_pet(connection, "O'Malley", "cat")
    expect("the saved rows", saved(connection), [("O'Malley", "cat")])


def find(student):
    expect("find_animal(connection, 'Tom')", student.find_animal(database(PETS), "Tom"), "cat")
    expect("find_animal(connection, 'Zed')", student.find_animal(database(PETS), "Zed"), None)


def add_many(student):
    connection = database()
    student.add_pets(connection, PETS)
    expect("the saved rows", saved(connection), PETS)


c.custom(1, "create_table", create, "CREATE TABLE pets (...) with commas between the columns.")
c.custom(2, "add_pet", add, "Did you use ? marks? Did you commit?")
c.custom(3, "pet_names", lambda s: expect("pet_names(connection)", s.pet_names(database(PETS)), ["Rex", "Tom"]),
         "Each row is a tuple. Take row[0].")
c.custom(4, "find_animal", find, "WHERE name = ? with (name,). fetchone() can give None.")
c.custom(5, "add_pets", add_many, "executemany, then commit.")

c.finish()
