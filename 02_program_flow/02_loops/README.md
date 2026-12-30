# Lesson 2.2: Loops

Loops repeat code so you don't have to copy and paste.

## `for`: when you know what to go through

```python
for number in range(1, 4):   # 1, 2, 3  (stops BEFORE 4)
    print(number)

for letter in "cat":         # c, a, t
    print(letter)
```

- `range(5)` is 0, 1, 2, 3, 4
- `range(2, 6)` is 2, 3, 4, 5
- `range(0, 10, 2)` is 0, 2, 4, 6, 8

## `while`: repeat until something changes

```python
lives = 3
while lives > 0:
    lives -= 1       # without this line it would never end!
```

`break` leaves a loop early. `continue` skips to the next time round.

## The accumulator pattern (you'll use this all the time)

```python
total = 0                    # 1. start before the loop
for number in range(1, 5):
    total += number          # 2. update inside the loop
print(total)                 # 3. use it after the loop: 10
```

## Common mistakes

- `range(1, 10)` stops at 9. To include 10, write `range(1, 11)`.
- Putting `total = 0` inside the loop, which resets it every time.
- Putting `return` inside the loop, which leaves after the first time round.
- An endless `while` loop. Press `Ctrl` + `C` to stop it.

## Your turn

1. In VS Code, open this lesson's folder in the Explorer on the left.
2. Open `lesson.py` and click ▷ to run it. Read the code next to its output, and do the
   **TRY IT** changes.
3. Open `exercises.py`, write your answers, and save the file.
4. Open `check.py` and click ▷ to test your answers. Fix and repeat until everything is ✅.
5. Compare your code with `solutions.py`. A different answer that passes is still right!

**Next:** [02_program_flow/03_functions](../../02_program_flow/03_functions/README.md)
