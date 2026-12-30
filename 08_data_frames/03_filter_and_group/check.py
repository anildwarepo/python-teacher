"""Run this file to check your answers in exercises.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from course_tools.checker import Checker, expect, printed_by  # noqa: E402,F401

c = Checker(__file__, needs=["pandas"])
import pandas as pd  # noqa: E402

DF = pd.DataFrame({
    "name": ["Ana", "Ben", "Cy", "Dee"],
    "sport": ["soccer", "chess", "soccer", "soccer"],
    "points": [40, 55, 10, 70],
})


def names(result):
    if result is None:
        return None
    expect("the type of the result", type(result).__name__, "DataFrame")
    return result["name"].tolist()


def per_sport(student):
    result = student.points_per_sport(DF.copy())
    expect("points_per_sport(df)", None if result is None else result.to_dict(), {"chess": 55, "soccer": 120})


c.custom(1, "in_sport", lambda s: expect("the names in soccer", names(s.in_sport(DF.copy(), "soccer")), ["Ana", "Cy", "Dee"]),
         'df[df["sport"] == sport]')
c.custom(2, "top_names", lambda s: expect("top_names(df, 2)", s.top_names(DF.copy(), 2), ["Dee", "Ben"]),
         "sort_values with ascending=False, then head(n)")
c.custom(3, "points_per_sport", per_sport, 'df.groupby("sport")["points"] and then .sum()')
c.custom(4, "strong_players",
         lambda s: expect("soccer players with 40 or more", names(s.strong_players(DF.copy(), "soccer", 40)), ["Ana", "Dee"]),
         "df[(first condition) & (second condition)]")
c.custom(5, "best_sport", lambda s: expect("best_sport(df)", s.best_sport(DF.copy()), "chess"),
         "Group, take the mean, then .idxmax()")

c.finish()
