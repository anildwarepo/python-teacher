"""LESSON 8.2: Data frames with pandas"""

from pathlib import Path

import pandas as pd

# --- Making a data frame from a dictionary of lists ---
pets = pd.DataFrame({
    "name": ["Rex", "Tom", "Bubbles"],
    "animal": ["dog", "cat", "fish"],
    "age": [4, 7, 1],
})
print(pets)

# --- Loading one from a CSV file ---
DATA = Path(__file__).parent.parent / "athletes.csv"
df = pd.read_csv(DATA)

# --- Look first ---
print(df.head(3))
print("Shape:", df.shape)
print("Columns:", list(df.columns))
print(df.describe())

# --- Choosing columns ---
print(df["name"].tolist())
print(df[["name", "points"]])

# --- Choosing rows and cells ---
print(df.loc[0])
print("Row 1's sport:", df.loc[1, "sport"])

# --- Working with a column ---
print("Average age:", df["age"].mean())
print(df["sport"].value_counts())

# --- New columns ---
df["age_next_year"] = df["age"] + 1
print(df[["name", "age", "age_next_year"]].head(3))

# --- Missing data: Finn has no points. pandas shows NaN ("not a number"). ---
print("Missing values:")
print(df.isna().sum())
print("The mean skips missing values:", round(df["points"].mean(), 2))
df["points"] = df["points"].fillna(0)      # or fill them in
print("Now Finn has", df.loc[5, "points"])

# TRY IT 1: show only the name and country columns.
# TRY IT 2: add a column called double_points.
# TRY IT 3: what is the oldest age? Use .max()
