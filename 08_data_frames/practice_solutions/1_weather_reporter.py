"""Module 8 practice 1: Weather reporter"""

from pathlib import Path

import pandas as pd

df = pd.read_csv(Path(__file__).parent.parent / "weather.csv")

hottest = df.loc[df["high"].idxmax()]          # the whole row with the highest high
print(f"Hottest: {hottest['day']} in {hottest['city']}, {hottest['high']} degrees")

print("\nAverage high:")
print(df.groupby("city")["high"].mean())
print("\nTotal rain:")
print(df.groupby("city")["rain"].sum())

df["difference"] = df["high"] - df["low"]
print("\nBiggest differences:")
print(df.sort_values("difference", ascending=False).head(3)[["city", "day", "difference"]])

print("\nDry days:")
print(df[df["rain"] == 0].groupby("city")["day"].count())
