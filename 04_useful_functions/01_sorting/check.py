"""Run this file to check your answers in exercises.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from course_tools.checker import Checker, expect, printed_by  # noqa: E402,F401

SONGS = [{"title": "Sky", "seconds": 200}, {"title": "Sea", "seconds": 95}]
c = Checker(__file__)
c.calls(1, "biggest_first", [(([3, 9, 1],), [9, 3, 1])], "sorted() has a reverse option. (.sort() returns None!)")
c.calls(2, "top_three", [(([5, 9, 1, 7],), [9, 7, 5]), (([2],), [2])], "Sort biggest first, then use [:3]")
c.calls(3, "by_length", [((["banana", "fig", "kiwi"],), ["fig", "kiwi", "banana"])], "key=len")
c.calls(4, "by_seconds", [((SONGS,), [SONGS[1], SONGS[0]])], 'key=lambda song: song["seconds"]')
c.calls(5, "leaderboard", [(({"Ana": 90, "Ben": 95, "Cy": 70},), ["Ben", "Ana", "Cy"])],
        "sorted(scores, ...) sorts the names. The key can look up scores[name].")

c.finish()
