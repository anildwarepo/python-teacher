"""Run this file to check your answers in exercises.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from course_tools.checker import Checker, expect, printed_by  # noqa: E402,F401

import tempfile

c = Checker(__file__)
folder = tempfile.TemporaryDirectory()       # deleted when the checker ends
path = Path(folder.name) / "test.txt"


def put(text):
    path.write_text(text, encoding="utf-8")


def get():
    return path.read_text(encoding="utf-8")


def save(student):
    put("old")
    student.save_text(path, "new text")
    expect("the file now contains", get(), "new text")


def lines(student):
    put("one\ntwo\n")
    expect("read_lines(path)", student.read_lines(path), ["one", "two"])


def add(student):
    put("one\n")
    student.add_line(path, "two")
    expect("the file now contains", get(), "one\ntwo\n")


def total(student):
    put("10\n20\n5\n")
    expect("sum_file(path)", student.sum_file(path), 35)


def words(student):
    put("hello big world\nbye\n")
    expect("count_words(path)", student.count_words(path), 4)
    missing = Path(folder.name) / "missing.txt"
    expect("count_words() for a missing file", student.count_words(missing), 0)


c.custom(1, "save_text", save, 'open(path, "w", encoding="utf-8")')
c.custom(2, "read_lines", lines, "Loop over the file and strip each line.")
c.custom(3, "add_line", add, 'Which mode adds to the end? Did you write "\\n"?')
c.custom(4, "sum_file", total, "Convert each line with int().")
c.custom(5, "count_words", words, ".read().split() and catch FileNotFoundError")

c.finish()
