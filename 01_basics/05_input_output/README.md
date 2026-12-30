# Lesson 1.5: Input and output

`print()` shows something. `input()` **asks** something and waits for the user to type.

```python
name = input("What is your name? ")
print(f"Hi {name}!")
```

## The most important rule

**`input()` always gives you a string**, even if the user types a number.

```python
age = input("Age? ")          # the user types 13, age is "13"
age + 1                       # TypeError!

age = int(input("Age? "))     # convert it straight away
age + 1                       # 14
```

## Print tricks

```python
print("a", "b", sep="-")     # a-b     what goes between things
print("Loading", end="...")  # what goes at the end, instead of a new line
print(f"{3.14159:.2f}")      # 3.14    two decimal places
```

## Common mistakes

- Forgetting `int()` or `float()` around a number the user types.
- Mixing up `print` and a value. `print` only shows things on the screen.
- Thinking the program froze. It might just be waiting for you to type!

## Your turn

1. In VS Code, open this lesson's folder in the Explorer on the left.
2. Open `lesson.py` and click ▷ to run it. Read the code next to its output, and do the
   **TRY IT** changes.
3. Open `exercises.py`, write your answers, and save the file.
4. Open `check.py` and click ▷ to test your answers. Fix and repeat until everything is ✅.
5. Compare your code with `solutions.py`. A different answer that passes is still right!

**Next:** [Module 1 practice](../practice.md): build real things with what you've learned
