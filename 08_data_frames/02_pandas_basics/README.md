# Lesson 8.2: Data frames with pandas

A **data frame** is a table in Python: rows, and columns with names. The **pandas** library is
the tool that data scientists use every day.

```python
import pandas as pd

df = pd.DataFrame({
    "name": ["Ana", "Ben"],
    "age": [13, 14],
})
df = pd.read_csv("students.csv")     # or load a file in one line!
```

## Look before you work

| Code | Shows |
|---|---|
| `df.head()` | the first 5 rows |
| `df.shape` | (rows, columns) |
| `df.columns` | the column names |
| `df.info()` | types and missing values |
| `df.describe()` | averages, min, max... |

## Choosing data

```python
df["age"]                    # one column (called a Series)
df[["name", "age"]]          # several columns: note the double brackets
df.loc[0]                    # the row labelled 0
df.loc[0, "name"]            # one cell
```

## New columns

```python
df["age_next_year"] = df["age"] + 1      # works on every row at once
```

## Common mistakes

- `df["name", "age"]` is a `KeyError`. You need `df[["name", "age"]]`.
- `df.shape` has no brackets, but `df.head()` does.
- Column names must match exactly, including capitals and spaces.

## Your turn

1. In VS Code, open this lesson's folder in the Explorer on the left.
2. Open `lesson.py` and click ▷ to run it. Read the code next to its output, and do the
   **TRY IT** changes.
3. Open `exercises.py`, write your answers, and save the file.
4. Open `check.py` and click ▷ to test your answers. Fix and repeat until everything is ✅.
5. Compare your code with `solutions.py`. A different answer that passes is still right!

**Next:** [08_data_frames/03_filter_and_group](../../08_data_frames/03_filter_and_group/README.md)
