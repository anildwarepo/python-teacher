# Lesson 5.2: Special methods

Try printing an object from the last lesson and you get something ugly:
`<__main__.Dog object at 0x10...>`. **Special methods** teach your objects how to
behave with Python's own tools.

They have two underscores on each side, so people call them "dunder" methods
(**d**ouble **under**score).

| Method | Python uses it for |
|---|---|
| `__init__` | making a new object |
| `__str__` | `print(x)` and `str(x)`: text for people |
| `__repr__` | lists and debugging: text for programmers |
| `__eq__` | `a == b` |
| `__len__` | `len(x)` |
| `__add__` | `a + b` |
| `__lt__` | `a < b`, and sorting |

```python
class Money:
    def __init__(self, amount):
        self.amount = amount

    def __str__(self):
        return f"${self.amount:.2f}"

print(Money(5))      # $5.00
```

You rarely call them yourself. You write `print(x)`, and Python calls `__str__`.

## Class attributes

A variable written directly in the class is **shared** by all its objects. Use it for
things that are the same for everyone.

## Common mistakes

- `__str__` must **return** a string, not print it.
- Without `__eq__`, two objects with the same data are not equal.

## Your turn

1. In VS Code, open this lesson's folder in the Explorer on the left.
2. Open `lesson.py` and click ▷ to run it. Read the code next to its output, and do the
   **TRY IT** changes.
3. Open `exercises.py`, write your answers, and save the file.
4. Open `check.py` and click ▷ to test your answers. Fix and repeat until everything is ✅.
5. Compare your code with `solutions.py`. A different answer that passes is still right!

**Next:** [05_object_oriented/03_encapsulation](../../05_object_oriented/03_encapsulation/README.md)
