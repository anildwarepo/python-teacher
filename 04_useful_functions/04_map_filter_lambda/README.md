# Lesson 4.4: lambda, map and filter

In Python, functions are values too. You can store them in variables and give them to
other functions.

## lambda: a tiny function without a name

```python
double = lambda n: n * 2

def double(n):          # the same thing
    return n * 2
```

Use a lambda when you need a small function **once**. Otherwise use `def`.

## map: do this to every item

```python
list(map(int, ["1", "2", "3"]))              # [1, 2, 3]
```

## filter: keep the items where the answer is True

```python
list(filter(lambda n: n > 2, [1, 2, 3, 4]))  # [3, 4]
```

`map` and `filter` often do the same job as a comprehension. Use whichever is easier to
read. You should be able to **read** both, because you'll meet both in other people's code.

## Common mistakes

- Forgetting `list(...)`. On their own, `map` and `filter` show something like `<map object at 0x...>`.
- Calling the function by accident: `map(int(), x)` should be `map(int, x)`.
- A `map` result can only be used once. Turn it into a list to keep it.

## Your turn

1. In VS Code, open this lesson's folder in the Explorer on the left.
2. Open `lesson.py` and click ▷ to run it. Read the code next to its output, and do the
   **TRY IT** changes.
3. Open `exercises.py`, write your answers, and save the file.
4. Open `check.py` and click ▷ to test your answers. Fix and repeat until everything is ✅.
5. Compare your code with `solutions.py`. A different answer that passes is still right!

**Next:** [04_useful_functions/05_standard_modules](../../04_useful_functions/05_standard_modules/README.md)
