# Lesson 3.1: Lists

A **list** keeps many values in order, in one variable.

```python
games = ["Chess", "Mario", "Tetris"]
games[0]              # "Chess"    positions start at 0, like strings
games[-1]             # "Tetris"   the last one
games[1] = "Zelda"    # change an item
len(games)            # 3
```

| Code | What it does |
|---|---|
| `games.append("Go")` | add to the end |
| `games.insert(0, "Go")` | add at a position |
| `games.remove("Go")` | remove the first matching item |
| `games.pop()` | remove **and return** the last item |
| `games.extend(["Go", "Uno"])` | add every item of another list |
| `games.count("Go")` | how many times is it there? |
| `games.index("Go")` | the position of the first one (`ValueError` if it's missing) |
| `games.reverse()` | turn the list around (changes the list) |
| `"Go" in games` | is it there? True or False |
| `games[1:3]` | a slice, as a new list |

Loop through the items directly:

```python
for game in games:
    print(game)
```

## Building a new list (a pattern to remember)

```python
big = []
for number in [4, 12, 7, 30]:
    if number > 10:
        big.append(number)     # [12, 30]
```

## Common mistakes

- `games = games.append("Go")` makes `games` become `None`! `append` changes the list itself. Just write `games.append("Go")`.
- `b = a` doesn't copy a list. Both names point to the **same** list. Use `b = a.copy()`.
- Removing items from a list while looping over it skips items. Build a new list instead.

## Your turn

1. In VS Code, open this lesson's folder in the Explorer on the left.
2. Open `lesson.py` and click ▷ to run it. Read the code next to its output, and do the
   **TRY IT** changes.
3. Open `exercises.py`, write your answers, and save the file.
4. Open `check.py` and click ▷ to test your answers. Fix and repeat until everything is ✅.
5. Compare your code with `solutions.py`. A different answer that passes is still right!

**Next:** [03_collections/02_tuples](../../03_collections/02_tuples/README.md)
