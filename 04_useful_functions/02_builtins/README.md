# Lesson 4.2: Built-in functions

These are always available. No import needed.

| Function | What it does | Example |
|---|---|---|
| `len`, `sum`, `min`, `max` | measure a collection | `max([3, 8])` is `8` |
| `abs(x)` | distance from zero | `abs(-5)` is `5` |
| `round(x, n)` | round | `round(2.567, 1)` is `2.6` |
| `enumerate(x)` | position **and** item | see below |
| `zip(a, b)` | pair up two lists | see below |
| `any(x)` | is at least one True? | `any([False, True])` is `True` |
| `all(x)` | are they all True? | `all([True, False])` is `False` |
| `reversed(x)` | go backwards | `list(reversed([1, 2]))` is `[2, 1]` |

```python
for position, name in enumerate(["Ana", "Ben"], start=1):
    print(position, name)              # 1 Ana, 2 Ben

for name, score in zip(["Ana", "Ben"], [90, 85]):
    print(name, score)                 # Ana 90, Ben 85
```

`zip` and `dict` together are great: `dict(zip(names, scores))`.

## Function, method or property?

Why is it `len(word)`, but `word.upper()`? Because they're different kinds of tool:

| Kind | How you write it | Examples |
|---|---|---|
| **Function** | `name(thing)` | `len(word)`, `sum(scores)`, `sorted(names)` |
| **Method** | `thing.name()` | `word.upper()`, `word.count("a")`, `names.append("Cy")` |
| **Attribute or property** | `thing.name` | `dog.age`, `account.balance` (Module 5) |

- A **function** stands alone. `len` works on many types: strings, lists, dictionaries, sets.
- A **method** belongs to one type. Strings have `.upper()`, but lists don't.
- An **attribute** or **property** is a piece of information, so it has no brackets.

To see everything that a value can do, type `dir("hello")` in the Python prompt.

## Common mistakes

- **Never name a variable `list`, `sum`, `max` or `str`.** You'd hide the real function!
- `zip` stops at the end of the shorter list.
- `max([])` is a `ValueError`. Use `max(numbers, default=0)`.

## Your turn

1. In VS Code, open this lesson's folder in the Explorer on the left.
2. Open `lesson.py` and click ▷ to run it. Read the code next to its output, and do the
   **TRY IT** changes.
3. Open `exercises.py`, write your answers, and save the file.
4. Open `check.py` and click ▷ to test your answers. Fix and repeat until everything is ✅.
5. Compare your code with `solutions.py`. A different answer that passes is still right!

**Next:** [04_useful_functions/03_comprehensions](../../04_useful_functions/03_comprehensions/README.md)
