# Lesson 3.5: Arrays and grids

An **array** is a row of values of the **same type**. In many languages arrays are the
main way to store data. In Python you'll normally use a **list** for this job.

Python has three choices:

| Choice | Use it for |
|---|---|
| `list` | almost everything |
| `array` (built in) | lots of numbers, using less memory |
| NumPy array | serious number work (you'll meet it in Module 8) |

## Grids: a list of lists (a 2D array)

Game boards, seating plans and pictures are all grids.

```python
grid = [
    [1, 2, 3],      # row 0
    [4, 5, 6],      # row 1
]
grid[1][2]          # row 1, column 2, which is 6
```

Always **row first, then column**. Use two loops to visit every cell:

```python
for row in grid:
    for cell in row:
        print(cell)
```

## Common mistakes

- `[[0] * 3] * 3` makes three names for the **same row**, so changing one changes all of them!
  Build each row in a loop instead.
- Mixing up `grid[column][row]` and `grid[row][column]`.

## Your turn

1. In VS Code, open this lesson's folder in the Explorer on the left.
2. Open `lesson.py` and click ▷ to run it. Read the code next to its output, and do the
   **TRY IT** changes.
3. Open `exercises.py`, write your answers, and save the file.
4. Open `check.py` and click ▷ to test your answers. Fix and repeat until everything is ✅.
5. Compare your code with `solutions.py`. A different answer that passes is still right!

**Next:** [03_collections/06_nested_data](../../03_collections/06_nested_data/README.md)
