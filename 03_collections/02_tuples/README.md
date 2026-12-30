# Lesson 3.2: Tuples

A **tuple** is like a list that **can't be changed**. It uses round brackets.

```python
point = (3, 7)
point[0]          # 3
point[0] = 5      # TypeError: tuples can't change
```

## Why use one?

- For things that belong together: `(x, y)`, `(name, age)`, `(red, green, blue)`
- To protect data that should never change
- To return several values from a function

## Unpacking

```python
x, y = point                     # x is 3, y is 7

players = [("Ana", 12), ("Ben", 9)]
for name, goals in players:      # unpack in a loop
    print(name, goals)
```

## List or tuple?

- A **list** is many things of the same kind, and it may grow: a list of scores.
- A **tuple** is one thing made of fixed parts: a point, a date.

## Common mistakes

- A tuple with one item needs a comma: `(5,)`. Without it, `(5)` is just the number 5.
- Unpacking into the wrong number of names is a `ValueError`.

## Your turn

1. In VS Code, open this lesson's folder in the Explorer on the left.
2. Open `lesson.py` and click ▷ to run it. Read the code next to its output, and do the
   **TRY IT** changes.
3. Open `exercises.py`, write your answers, and save the file.
4. Open `check.py` and click ▷ to test your answers. Fix and repeat until everything is ✅.
5. Compare your code with `solutions.py`. A different answer that passes is still right!

**Next:** [03_collections/03_dictionaries](../../03_collections/03_dictionaries/README.md)
