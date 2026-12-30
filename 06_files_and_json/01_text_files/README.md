# Lesson 6.1: Text files

Variables disappear when your program ends. **Files** remember.

```python
with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("Hello\n")

with open("notes.txt", encoding="utf-8") as file:
    text = file.read()
```

| Mode | Meaning |
|---|---|
| `"r"` | read (this is the default) |
| `"w"` | write: **erases the old file first!** |
| `"a"` | append: add to the end |

- `with` closes the file for you, even if there's an error.
- `encoding="utf-8"` makes accents and emoji work on every computer.
- `\n` means "new line". `write` doesn't add it for you.

## Reading line by line

```python
for line in file:
    print(line.strip())      # strip removes the \n
```

## Where is my file?

A plain file name is looked up in the folder your terminal is in. To always use the folder
your **program** is in:

```python
from pathlib import Path
FOLDER = Path(__file__).parent
path = FOLDER / "notes.txt"
```

## Common mistakes

- Opening with `"w"` when you wanted `"a"`. The old contents are gone.
- Forgetting `.strip()`, which leaves invisible `\n` characters that break comparisons.
- Everything you read is a **string**, even numbers. Convert them.

## Your turn

1. In VS Code, open this lesson's folder in the Explorer on the left.
2. Open `lesson.py` and click ▷ to run it. Read the code next to its output, and do the
   **TRY IT** changes.
3. Open `exercises.py`, write your answers, and save the file.
4. Open `check.py` and click ▷ to test your answers. Fix and repeat until everything is ✅.
5. Compare your code with `solutions.py`. A different answer that passes is still right!

**Next:** [06_files_and_json/02_csv_files](../../06_files_and_json/02_csv_files/README.md)
