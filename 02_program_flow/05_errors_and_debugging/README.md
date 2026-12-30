# Lesson 2.5: Errors and debugging

## Catching errors

Some problems aren't your fault, like a user typing "ten" instead of 10.
Use `try` and `except` so the program can recover.

```python
try:
    age = int(input("Age? "))
except ValueError:
    print("Please type a number")
```

- Python runs the `try` part. If that error happens, it jumps to `except`.
- **Name the error** you expect. A plain `except:` hides real bugs from you.
- `else` runs if nothing went wrong. `finally` always runs.

## Raising errors

Your functions can complain about bad values too:

```python
if age < 0:
    raise ValueError("age can't be negative")
```

## Debugging: finding bugs like a detective

1. **Read** the last line of the error and the line number.
2. **Print** variables to see what is really in them. `print(f"{total=}")` shows the name and the value.
3. **Guess** what's wrong, change **one** thing, and test again.

In VS Code you can also click to the left of a line number to add a red dot (a
**breakpoint**), then press `F5` and choose "Python File". The program pauses there and
shows every variable. Press `F10` to go one line at a time.

## Common mistakes

- Putting too much code inside `try`. Keep it small.
- Changing five things at once, so you don't know which one fixed it.

## Your turn

1. In VS Code, open this lesson's folder in the Explorer on the left.
2. Open `lesson.py` and click ▷ to run it. Read the code next to its output, and do the
   **TRY IT** changes.
3. Open `exercises.py`, write your answers, and save the file.
4. Open `check.py` and click ▷ to test your answers. Fix and repeat until everything is ✅.
5. Compare your code with `solutions.py`. A different answer that passes is still right!

**Next:** [Module 2 practice](../practice.md): build real things with what you've learned
