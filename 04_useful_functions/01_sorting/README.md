# Lesson 4.1: Sorting

```python
numbers = [3, 1, 2]
sorted(numbers)      # [1, 2, 3]   a NEW list, numbers is unchanged
numbers.sort()       # changes numbers itself, and returns None
```

| Option | What it does |
|---|---|
| `sorted(x, reverse=True)` | biggest first |
| `sorted(x, key=len)` | sort by length |
| `sorted(x, key=str.lower)` | ignore capitals |

## key: "sort by what?"

`key` is a function that Python runs on every item to decide the order.

```python
def get_goals(player):
    return player["goals"]

sorted(players, key=get_goals, reverse=True)
```

For a tiny function like that, use a **lambda**, which is a function in one line:

```python
sorted(players, key=lambda player: player["goals"], reverse=True)
```

Read it as "given a player, use its goals".

## Common mistakes

- `numbers = numbers.sort()` makes `numbers` become `None`.
- Writing `key=len()`. Give it the function itself, without brackets: `key=len`.
- Sorting a list that mixes text and numbers is a `TypeError`.
- Text numbers sort as text: `"10"` comes before `"9"`.

## Your turn

1. In VS Code, open this lesson's folder in the Explorer on the left.
2. Open `lesson.py` and click ▷ to run it. Read the code next to its output, and do the
   **TRY IT** changes.
3. Open `exercises.py`, write your answers, and save the file.
4. Open `check.py` and click ▷ to test your answers. Fix and repeat until everything is ✅.
5. Compare your code with `solutions.py`. A different answer that passes is still right!

**Next:** [04_useful_functions/02_builtins](../../04_useful_functions/02_builtins/README.md)
