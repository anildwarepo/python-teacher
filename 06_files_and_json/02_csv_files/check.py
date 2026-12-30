"""Run this file to check your answers in exercises.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from course_tools.checker import Checker, expect, printed_by  # noqa: E402,F401

import csv
import tempfile

c = Checker(__file__)
folder = tempfile.TemporaryDirectory()
path = Path(folder.name) / "players.csv"
path.write_text('name,points\nAna,42\n"Li, Eva",10\n', encoding="utf-8")


def save(student):
    new_path = Path(folder.name) / "new.csv"
    student.save_players(new_path, [{"name": "Ana", "points": 42}, {"name": "Li, Eva", "points": 10}])
    if not new_path.exists():
        expect("the file", "was not created", "a CSV file")
    with open(new_path, newline="", encoding="utf-8") as file:
        rows = list(csv.reader(file))
    expect("the rows in the file", rows, [["name", "points"], ["Ana", "42"], ["Li, Eva", "10"]])


c.custom(1, "read_names", lambda s: expect("read_names(path)", s.read_names(path), ["Ana", "Li, Eva"]),
         'csv.DictReader(file) gives you rows. Use row["name"].')
c.custom(2, "total_points", lambda s: expect("total_points(path)", s.total_points(path), 52), "Convert with int() first.")
c.custom(3, "points_by_name",
         lambda s: expect("points_by_name(path)", s.points_by_name(path), {"Ana": 42, "Li, Eva": 10}),
         "Fill a dictionary while you loop over the rows.")
c.custom(4, "save_players", save, "DictWriter, then writeheader(), then writerows(players)")

c.finish()
