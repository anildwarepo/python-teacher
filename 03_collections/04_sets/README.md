# Lesson 3.4: Sets

A **set** is a collection with **no duplicates** and **no order**.

```python
colors = {"red", "blue", "red"}
colors                       # {"red", "blue"}  only one red
colors.add("green")
"blue" in colors             # True, and very fast
```

## The most useful trick: removing duplicates

```python
set([1, 2, 2, 3, 3])         # {1, 2, 3}
len(set(names))              # how many DIFFERENT names?
```

## Comparing groups

```python
soccer = {"Ana", "Ben", "Cy"}
chess  = {"Cy", "Dee"}

soccer & chess    # in BOTH:              {"Cy"}
soccer | chess    # in EITHER:            all four
soccer - chess    # in soccer, NOT chess: {"Ana", "Ben"}
soccer ^ chess    # in only ONE of them:  {"Ana", "Ben", "Dee"}
```

## Common mistakes

- `{}` is an empty **dictionary**. An empty set is `set()`.
- Sets have no positions, so `colors[0]` is an error.
- Don't rely on the order. Use `sorted(my_set)` to get an ordered list.

## Your turn

1. In VS Code, open this lesson's folder in the Explorer on the left.
2. Open `lesson.py` and click ▷ to run it. Read the code next to its output, and do the
   **TRY IT** changes.
3. Open `exercises.py`, write your answers, and save the file.
4. Open `check.py` and click ▷ to test your answers. Fix and repeat until everything is ✅.
5. Compare your code with `solutions.py`. A different answer that passes is still right!

**Next:** [03_collections/05_arrays_and_grids](../../03_collections/05_arrays_and_grids/README.md)
