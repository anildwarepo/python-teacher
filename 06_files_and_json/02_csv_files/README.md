# Lesson 6.2: CSV files

**CSV** means "comma-separated values". It's a table saved as text, and every spreadsheet
program can open it.

```
name,age,sport
Ana,13,soccer
Ben,14,chess
```

Use the `csv` module instead of `split(",")`. It understands tricky values, like
`"Smith, Jo"`, that have a comma inside.

## Reading: each row becomes a dictionary

```python
import csv

with open("students.csv", newline="", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        print(row["name"], int(row["age"]))
```

## Writing

```python
with open("out.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "age"])
    writer.writeheader()
    writer.writerow({"name": "Ana", "age": 13})
```

## Common mistakes

- **Every value is text.** `row["age"]` is `"13"`, so use `int(...)`.
- Forgetting `newline=""`. On Windows you'd get blank rows.
- A `KeyError` usually means the heading is spelled differently in the file.

## Your turn

1. In VS Code, open this lesson's folder in the Explorer on the left.
2. Open `lesson.py` and click ▷ to run it. Read the code next to its output, and do the
   **TRY IT** changes.
3. Open `exercises.py`, write your answers, and save the file.
4. Open `check.py` and click ▷ to test your answers. Fix and repeat until everything is ✅.
5. Compare your code with `solutions.py`. A different answer that passes is still right!

**Next:** [06_files_and_json/03_json](../../06_files_and_json/03_json/README.md)
