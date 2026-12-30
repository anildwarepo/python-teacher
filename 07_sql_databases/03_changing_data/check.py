"""Run this file to check your answers in exercises.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from course_tools.checker import Checker, expect, printed_by  # noqa: E402,F401

import sqlite3

c = Checker(__file__)


def database():
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE players (id INTEGER PRIMARY KEY, name TEXT, coins INTEGER)")
    db.executemany("INSERT INTO players (name, coins) VALUES (?, ?)", [("Ana", 50), ("Ben", 5), ("Cy", 20)])
    db.commit()
    return db


def saved(db):
    db.rollback()
    return db.execute("SELECT name, coins FROM players ORDER BY id").fetchall()


def add(student):
    db = database()
    expect("the id from add_player", student.add_player(db, "Dee"), 4)
    expect("the saved players", saved(db), [("Ana", 50), ("Ben", 5), ("Cy", 20), ("Dee", 0)])


def set_coins(student):
    db = database()
    student.set_coins(db, 2, 99)
    expect("the saved players", saved(db), [("Ana", 50), ("Ben", 99), ("Cy", 20)])


def delete(student):
    db = database()
    student.delete_player(db, 1)
    expect("the saved players", saved(db), [("Ben", 5), ("Cy", 20)])


def everyone(student):
    db = database()
    student.give_everyone(db, 10)
    expect("the saved players", saved(db), [("Ana", 60), ("Ben", 15), ("Cy", 30)])


def poor(student):
    db = database()
    expect("remove_poor_players(db, 20)", student.remove_poor_players(db, 20), 1)
    expect("the saved players", saved(db), [("Ana", 50), ("Cy", 20)])


c.custom(1, "add_player", add, "INSERT, commit, then return cursor.lastrowid")
c.custom(2, "set_coins", set_coins, "UPDATE players SET coins = ? WHERE id = ?   Check the order of your values.")
c.custom(3, "delete_player", delete, "DELETE FROM players WHERE id = ?")
c.custom(4, "give_everyone", everyone, "SET coins = coins + ?")
c.custom(5, "remove_poor_players", poor, "cursor.rowcount tells you how many rows were deleted.")

c.finish()
