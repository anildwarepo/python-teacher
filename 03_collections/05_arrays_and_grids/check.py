"""Run this file to check your answers in exercises.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from course_tools.checker import Checker, expect, printed_by  # noqa: E402,F401

GRID = [[1, 2, 3], [4, 5, 1]]
ROW = [["O", "X", "O"], ["X", "X", "X"], ["O", "O", " "]]
COLUMN = [["O", "X", " "], ["O", "X", " "], ["O", " ", "X"]]
c = Checker(__file__)
c.calls(1, "get_cell", [((GRID, 1, 0), 4), ((GRID, 0, 2), 3)], "grid[row][column]")
c.calls(2, "grid_total", [((GRID,), 16)], "Loop over the rows. sum(row) adds up one row.")
c.calls(3, "count_in_grid", [((GRID, 1), 2), ((GRID, 9), 0)], "You need a loop inside a loop.")
c.calls(4, "get_column", [((GRID, 0), [1, 4]), ((GRID, 2), [3, 1])], "Collect row[column] from each row.")
c.calls(5, "has_won", [((ROW, "X"), True), ((ROW, "O"), False), ((COLUMN, "O"), True), ((COLUMN, "X"), False)],
        "Your get_column function makes columns as easy as rows.")

c.finish()
