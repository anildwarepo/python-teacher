"""Run this file to check your answers in exercises.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from course_tools.checker import Checker, expect, printed_by  # noqa: E402,F401

c = Checker(__file__)


def book(student):
    novel = student.Book("Holes", 233)
    expect("book.title", novel.title, "Holes")
    expect("book.pages", novel.pages, 233)


def long_book(student):
    expect('Book("A", 301).is_long()', student.Book("A", 301).is_long(), True)
    expect('Book("B", 300).is_long()', student.Book("B", 300).is_long(), False)


def player(student):
    ana, ben = student.Player("Ana"), student.Player("Ben")
    expect("player.name", ana.name, "Ana")
    expect("player.health at the start", ana.health, 100)
    ana.take_damage(30)
    expect("health after take_damage(30)", ana.health, 70)
    expect("is_alive() with 70 health", ana.is_alive(), True)
    ana.take_damage(500)
    expect("health after take_damage(500)", ana.health, 0)
    expect("is_alive() with 0 health", ana.is_alive(), False)
    expect("another player's health", ben.health, 100)


def counter(student):
    clicks = student.Counter()
    expect("count at the start", clicks.count, 0)
    clicks.add()
    clicks.add()
    expect("count after add() twice", clicks.count, 2)
    clicks.reset()
    expect("count after reset()", clicks.count, 0)


c.custom(1, "Book", book, "self.title = title")
c.custom(2, "is_long", long_book, "Compare self.pages with 300. Should exactly 300 count?")
c.custom(3, "Player", player, "Use self.health everywhere, and stop it going below 0.")
c.custom(4, "Counter", counter, "You need __init__, add and reset. All of them take self.")

c.finish()
