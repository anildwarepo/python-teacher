# Lesson 2.1: Making decisions with if

Programs normally run from top to bottom. `if` lets them **choose**.

```python
if score >= 90:
    print("Amazing!")
elif score >= 50:
    print("You passed")
else:
    print("Try again")
```

- Python checks from the top and runs the **first** one that is true, then skips the rest.
- `elif` means "otherwise, if". You can have as many as you like, or none.
- `else` catches everything left over.
- The **colon** and the **4 spaces** matter. The spaces show which lines belong to the `if`.

## A first look at functions

To test your code with many values, the exercises now look like this:

```python
def is_hot(temperature):
    if temperature > 30:
        return True
    return False
```

You'll learn functions properly in lesson 2.3. For now:

- `temperature` is a variable that is already filled in for you.
- Write your code inside, indented by 4 spaces, where it says `pass`. Delete the `pass`.
- `return` gives your answer. Use it instead of `print`.

## Common mistakes

- `if x = 5:` should be `if x == 5:`
- Wrong order: if you check `score >= 50` first, a score of 95 never reaches `score >= 90`.
- Forgetting the colon.

## Your turn

1. In VS Code, open this lesson's folder in the Explorer on the left.
2. Open `lesson.py` and click ▷ to run it. Read the code next to its output, and do the
   **TRY IT** changes.
3. Open `exercises.py`, write your answers, and save the file.
4. Open `check.py` and click ▷ to test your answers. Fix and repeat until everything is ✅.
5. Compare your code with `solutions.py`. A different answer that passes is still right!

**Next:** [02_program_flow/02_loops](../../02_program_flow/02_loops/README.md)
