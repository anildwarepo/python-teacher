# Lesson 1.3: Strings

A **string** is text: letters in a row, inside `"double"` or `'single'` quotes.

## Every letter has a position (an index), starting at 0

```
 P  y  t  h  o  n
 0  1  2  3  4  5
-6 -5 -4 -3 -2 -1
```

```python
word = "Python"
word[0]      # "P"     the first letter
word[-1]     # "n"     the last letter
word[0:2]    # "Py"    a slice: starts at 0, stops BEFORE 2
word[::-1]   # "nohtyP"  backwards
len(word)    # 6
```

## f-strings: the best way to mix text and values

```python
name = "Ana"
f"Hi {name}, you have {3 + 4} points"   # note the f before the quote
```

## Useful methods

`.upper()` `.lower()` `.title()` `.strip()` (remove outside spaces) `.replace(old, new)`
`.count(x)` `.split()` `.startswith(x)`

Strings **can't be changed**. `word.upper()` makes a *new* string, so store it: `word = word.upper()`.

## Common mistakes

- Forgetting the `f`: `"Hi {name}"` prints the curly brackets.
- `word[6]` on a 6-letter word is an `IndexError`. The last position is 5.
- `'It's'` breaks because the apostrophe ends the string. Use `"It's"`.

## Your turn

1. In VS Code, open this lesson's folder in the Explorer on the left.
2. Open `lesson.py` and click ▷ to run it. Read the code next to its output, and do the
   **TRY IT** changes.
3. Open `exercises.py`, write your answers, and save the file.
4. Open `check.py` and click ▷ to test your answers. Fix and repeat until everything is ✅.
5. Compare your code with `solutions.py`. A different answer that passes is still right!

**Next:** [01_basics/04_operators](../../01_basics/04_operators/README.md)
