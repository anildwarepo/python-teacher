"""Run this file to check your answers in exercises.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from course_tools.checker import Checker, expect, printed_by  # noqa: E402,F401

import json
import tempfile

c = Checker(__file__)
folder = tempfile.TemporaryDirectory()
path = Path(folder.name) / "data.json"


def save(student):
    student.save(path, {"a": [1, 2]})
    if not path.exists():
        expect("the file", "was not created", "a JSON file")
    text = path.read_text(encoding="utf-8")
    expect("the data in the file", json.loads(text), {"a": [1, 2]})
    expect("does the file use an indent of 2?", '\n  "a"' in text, True)


def load(student):
    path.write_text('{"x": true}', encoding="utf-8")
    expect("load(path)", student.load(path), {"x": True})
    expect("load() for a missing file", student.load(Path(folder.name) / "missing.json"), {})


def high_score(student):
    path.write_text('{"Ana": 50}', encoding="utf-8")
    for name, score in [("Ana", 40), ("Ben", 10), ("Ana", 70)]:
        student.update_high_score(path, name, score)
    expect("the file after Ana 40, Ben 10, Ana 70", json.loads(path.read_text(encoding="utf-8")), {"Ana": 70, "Ben": 10})


c.calls(1, "parse", [(('{"ok": true, "n": [1, 2]}',), {"ok": True, "n": [1, 2]})], "json.loads for a string")
c.custom(2, "save", save, "json.dump(data, file, indent=2)")
c.custom(3, "load", load, "json.load(file) and catch FileNotFoundError")
c.calls(4, "experts", [(('{"players": [{"name": "Ana", "level": 5}, {"name": "Ben", "level": 2}]}',), ["Ana"])],
        "Load the text first. Then loop over data[\"players\"].")
c.custom(5, "update_high_score", high_score, "Load, check with an if, change, save.")

c.finish()
