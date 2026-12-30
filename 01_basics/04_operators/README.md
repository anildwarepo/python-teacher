# Lesson 1.4: Operators

## Maths

| Operator | Meaning | Example |
|---|---|---|
| `+ - *` | add, subtract, multiply | `3 * 4` is `12` |
| `/` | divide (gives a decimal) | `7 / 2` is `3.5` |
| `//` | divide, whole part only | `7 // 2` is `3` |
| `%` | the **remainder** | `7 % 2` is `1` |
| `**` | power | `2 ** 3` is `8` |

If 7 cookies are shared by 2 people, each gets `7 // 2 = 3` and `7 % 2 = 1` is left over.

`n % 2 == 0` is the classic test for an **even** number.

Python follows the maths order: brackets, powers, multiply and divide, add and subtract.

## Comparing (the answer is always `True` or `False`)

`==` equal, `!=` not equal, `<`, `>`, `<=`, `>=`

## Logic

- `a and b`: True when **both** are True
- `a or b`: True when **at least one** is True
- `not a`: flips it

## Common mistakes

- `=` stores a value. `==` asks "are these equal?"
- `a + b / 2` divides only `b`. For an average write `(a + b) / 2`.
- `x == 1 or 2` doesn't do what it says. Write `x == 1 or x == 2`.

## Your turn

1. In VS Code, open this lesson's folder in the Explorer on the left.
2. Open `lesson.py` and click ▷ to run it. Read the code next to its output, and do the
   **TRY IT** changes.
3. Open `exercises.py`, write your answers, and save the file.
4. Open `check.py` and click ▷ to test your answers. Fix and repeat until everything is ✅.
5. Compare your code with `solutions.py`. A different answer that passes is still right!

**Next:** [01_basics/05_input_output](../../01_basics/05_input_output/README.md)
