"""LESSON 8.3: Filtering, sorting and grouping"""

import sqlite3
from pathlib import Path

import pandas as pd

FOLDER = Path(__file__).parent
OUTPUT = FOLDER / "output"
OUTPUT.mkdir(exist_ok=True)

df = pd.read_csv(FOLDER.parent / "athletes.csv")
df["points"] = df["points"].fillna(0)

# --- Filtering ---
print(df[df["points"] > 50])
print(df[(df["sport"] == "chess") & (df["age"] >= 14)])

# --- Sorting ---
top = df.sort_values("points", ascending=False).head(3)
print("Top 3:")
print(top[["name", "points"]])

# --- Grouping ---
print(df.groupby("sport")["points"].mean())

# --- Several summaries at once ---
print(df.groupby("country")["points"].agg(["count", "mean", "max"]))

# --- Merging: like a SQL JOIN ---
capitals = pd.DataFrame({
    "country": ["Peru", "Norway", "Italy"],
    "capital": ["Lima", "Oslo", "Rome"],
})
print(df.merge(capitals, on="country")[["name", "country", "capital"]])

# --- Saving to a file ---
top.to_csv(OUTPUT / "top_athletes.csv", index=False)
print("Saved", OUTPUT / "top_athletes.csv")

# --- pandas and SQL work together ---
connection = sqlite3.connect(":memory:")
df.to_sql("athletes", connection, index=False)
print(pd.read_sql("SELECT sport, COUNT(*) AS athletes FROM athletes GROUP BY sport", connection))
connection.close()

# TRY IT 1: show the athletes from Peru.
# TRY IT 2: find the highest points in each sport.
# TRY IT 3: find a CSV file about something you like, and ask it 3 questions.
