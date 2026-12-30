# Lesson 1.2: Data types

Every value has a **type**. The type decides what you can do with it.

| Type | Name in Python | Example |
|---|---|---|
| Whole number | `int` | `42` |
| Decimal number | `float` | `3.14` |
| Text | `str` (string) | `"hello"` |
| True or false | `bool` | `True` |
| Nothing | `NoneType` | `None` |

Ask Python with `type(value)`.

## Why it matters

```python
5 + 5        # 10     numbers are added
"5" + "5"    # "55"   text is joined
"5" + 5      # TypeError! Python won't guess what you meant
```

## Converting

`int("5")` gives `5`, `str(5)` gives `"5"`, `float("2.5")` gives `2.5`.

`int(3.9)` gives `3`: it **chops off** the decimal part, it doesn't round. Use `round(3.9)` to get `4`.

## Common mistakes

- `"42"` is text, not a number. The quotes decide.
- `true` is an error. Write `True` with a capital T.
- `int("3.5")` is a `ValueError`. Use `float("3.5")`.

## Your turn

1. In VS Code, open this lesson's folder in the Explorer on the left.
2. Open `lesson.py` and click ▷ to run it. Read the code next to its output, and do the
   **TRY IT** changes.
3. Open `exercises.py`, write your answers, and save the file.
4. Open `check.py` and click ▷ to test your answers. Fix and repeat until everything is ✅.
5. Compare your code with `solutions.py`. A different answer that passes is still right!

**Next:** [01_basics/03_strings](../../01_basics/03_strings/README.md)
