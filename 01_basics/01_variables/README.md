# Lesson 1.1: Variables

A **variable** is a name for a value, like a label stuck on a box.

```python
score = 10          # put 10 in the box labelled "score"
print(score)        # look in the box: 10
score = score + 5   # work out 10 + 5, then store it back in the box
print(score)        # 15
```

`=` does not mean "equals" like in maths. It means **"store the right side in the name on the left"**.

## Naming rules

- Use lowercase letters, numbers and underscores: `player_name`, `level2`
- Don't start with a number: `2nd_player` is an error
- No spaces or dashes
- Capitals matter: `Score` and `score` are different variables
- Pick names that explain themselves: `lives_left` beats `x`

## Common mistakes

| Mistake | Why it breaks |
|---|---|
| `name = Maya` | Text needs quotes: `"Maya"` |
| `10 = score` | The name goes on the left |
| Using `scoer` | A typo is a different name, so you get a `NameError` |

## Your turn

1. In VS Code, open this lesson's folder in the Explorer on the left.
2. Open `lesson.py` and click ▷ to run it. Read the code next to its output, and do the
   **TRY IT** changes.
3. Open `exercises.py`, write your answers, and save the file.
4. Open `check.py` and click ▷ to test your answers. Fix and repeat until everything is ✅.
5. Compare your code with `solutions.py`. A different answer that passes is still right!

**Next:** [01_basics/02_data_types](../../01_basics/02_data_types/README.md)
