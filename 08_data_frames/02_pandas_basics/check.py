"""Run this file to check your answers in exercises.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from course_tools.checker import Checker, expect, printed_by  # noqa: E402,F401

c = Checker(__file__, needs=["pandas"])
import pandas as pd  # noqa: E402


def table():
    return pd.DataFrame({"name": ["Ana", "Ben", "Cy"], "points": [10, 20, 60]})


def make(student):
    df = student.make_table(["Ana", "Ben"], [10, 20])
    expect("the type", type(df).__name__, "DataFrame")
    expect("the data", df.to_dict("list"), {"name": ["Ana", "Ben"], "points": [10, 20]})


def bonus(student):
    df = student.add_bonus(table())
    expect("the type", type(df).__name__, "DataFrame")
    expect("the columns", list(df.columns), ["name", "points", "bonus"])
    expect("the bonus column", df["bonus"].tolist(), [20, 40, 120])


def missing(student):
    df = pd.DataFrame({"name": ["Ana", "Ben"], "points": [10, None]})
    expect("total_with_missing(df)", student.total_with_missing(df), 10.0)


c.custom(1, "make_table", make, 'pd.DataFrame({"name": names, ...})')
c.custom(2, "count_rows", lambda s: expect("count_rows(df)", s.count_rows(table()), 3), "len(df) or df.shape[0]")
c.custom(3, "average_points", lambda s: expect("average_points(df)", s.average_points(table()), 30.0), 'df["points"].mean()')
c.custom(4, "add_bonus", bonus, 'df["bonus"] = ... and then return df')
c.custom(5, "total_with_missing", missing, ".fillna(0) and then .sum()")

c.finish()
