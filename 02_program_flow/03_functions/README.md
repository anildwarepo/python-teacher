# Lesson 2.3: Functions

A function is like a recipe: you write it once, then use it whenever you want.
The **parameters** are the ingredients, and `return` hands back the finished dish.

```python
def total_points(two_pointers, three_pointers):    # define it
    """Return the points a basketball player scored."""
    return two_pointers * 2 + three_pointers * 3

points = total_points(4, 2)                        # call it
```

- Defining a function doesn't run it. **Calling** it, with brackets, does.
- The text in `"""triple quotes"""` is a **docstring**. It says what the function does.

## return is not print

- `print` shows a value to a **human**.
- `return` gives a value back to the **program**, so it can be stored and used again.
- A function without `return` gives back `None`.
- `return` also ends the function immediately.

## Default values and named arguments

```python
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

greet("Zoe")                     # Hello, Zoe!
greet("Zoe", greeting="Hola")    # Hola, Zoe!
```

## Scope

Variables made inside a function only exist inside it. Send values **in** with
parameters and **out** with `return`.

## Common mistakes

- Printing when you should return.
- Forgetting the brackets: `greet` is the function, `greet("Zoe")` runs it.
- Calling a function above the place where it is defined.

## Your turn

1. In VS Code, open this lesson's folder in the Explorer on the left.
2. Open `lesson.py` and click ▷ to run it. Read the code next to its output, and do the
   **TRY IT** changes.
3. Open `exercises.py`, write your answers, and save the file.
4. Open `check.py` and click ▷ to test your answers. Fix and repeat until everything is ✅.
5. Compare your code with `solutions.py`. A different answer that passes is still right!

**Next:** [02_program_flow/04_main](../../02_program_flow/04_main/README.md)
