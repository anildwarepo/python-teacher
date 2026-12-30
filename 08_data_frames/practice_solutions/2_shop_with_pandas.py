"""Module 8 practice 2: School shop, the quick way"""

from pathlib import Path

import pandas as pd

COURSE = Path(__file__).parent.parent.parent
df = pd.read_csv(COURSE / "06_files_and_json" / "sales.csv")

df["money"] = df["quantity"] * df["price"]
print(f"Total: ${df['money'].sum():.2f}")

by_day = df.groupby("day")["money"].sum()
print(f"Best day: {by_day.idxmax()} (${by_day.max():.2f})")

by_item = df.groupby("item")[["quantity", "money"]].sum()
print(by_item.sort_values("money", ascending=False))

# For each item, find the label of the row with the biggest quantity.
busiest = df.loc[df.groupby("item")["quantity"].idxmax()]
print(busiest[["item", "day", "quantity"]])
