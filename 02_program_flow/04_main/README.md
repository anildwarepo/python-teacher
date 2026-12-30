# Lesson 2.4: main() and organising a program

Bigger programs need a clear starting point. Python programmers use this shape:

```python
def add(a, b):          # 1. small functions that each do one job
    return a + b


def main():             # 2. main tells the story of the program
    print(add(2, 3))


if __name__ == "__main__":   # 3. start here, if this file is being run
    main()
```

## What does that strange `if` mean?

Python gives every file a variable called `__name__`.

- **Run** the file: `__name__` is `"__main__"`, so `main()` starts.
- **Import** the file from another one: `__name__` is the file's name, so `main()` doesn't start.

That means other files can borrow your functions without running your whole program.
Our `check.py` does exactly this with your `exercises.py`!

## Modules

Any Python file is a **module**. This lesson includes `game_tools.py`, and `lesson.py` uses it:

```python
import game_tools
game_tools.damage(10, 3)

from game_tools import damage     # or take just one thing
damage(10, 3)
```

## Common mistakes

- Defining `main()` but never calling it, so nothing happens.
- Only one underscore. It's two on each side: `__name__`.
- Naming your own file `random.py` or `math.py`. It hides Python's real module!

## Your turn

1. In VS Code, open this lesson's folder in the Explorer on the left.
2. Open `lesson.py` and click ▷ to run it. Read the code next to its output, and do the
   **TRY IT** changes.
3. Open `exercises.py`, write your answers, and save the file.
4. Open `check.py` and click ▷ to test your answers. Fix and repeat until everything is ✅.
5. Compare your code with `solutions.py`. A different answer that passes is still right!

**Next:** [02_program_flow/05_errors_and_debugging](../../02_program_flow/05_errors_and_debugging/README.md)
