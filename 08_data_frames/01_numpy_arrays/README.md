# Lesson 8.1: NumPy arrays

> First time in this module? Do the [setup](../README.md) first.

A **NumPy array** is a list built for maths. You can work on **all the numbers at once**, with no loop.

```python
import numpy as np            # everybody uses the short name np

scores = np.array([70, 80, 90])
scores + 5                    # [75 85 95]
scores * 2                    # [140 160 180]
scores.mean()                 # 80.0
```

Compare that with a list: `[70, 80, 90] * 2` gives `[70, 80, 90, 70, 80, 90]`.

## Filtering with True and False

```python
scores > 75                   # [False  True  True]
scores[scores > 75]           # [80 90]
```

Read `scores[scores > 75]` as "scores **where** scores is above 75".

## 2D arrays

```python
grid = np.array([[1, 2, 3], [4, 5, 6]])
grid.shape                    # (2, 3): 2 rows, 3 columns
grid[1, 2]                    # 6: row 1, column 2
grid[:, 0]                    # [1 4]: all rows, column 0
grid.sum(axis=0)              # [5 7 9]: add DOWN each column
grid.sum(axis=1)              # [6 15]: add ACROSS each row
```

## Common mistakes

- Use `&` and `|`, not `and` and `or`, and add brackets: `scores[(scores > 50) & (scores < 90)]`
- Arrays you do maths with must be the same shape.
- All items have the same type. `np.array([1, "a"])` turns the 1 into text.

## Your turn

1. In VS Code, open this lesson's folder in the Explorer on the left.
2. Open `lesson.py` and click ▷ to run it. Read the code next to its output, and do the
   **TRY IT** changes.
3. Open `exercises.py`, write your answers, and save the file.
4. Open `check.py` and click ▷ to test your answers. Fix and repeat until everything is ✅.
5. Compare your code with `solutions.py`. A different answer that passes is still right!

**Next:** [08_data_frames/02_pandas_basics](../../08_data_frames/02_pandas_basics/README.md)
