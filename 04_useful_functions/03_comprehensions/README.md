# Lesson 4.3: Comprehensions

A comprehension builds a list in **one line**. These two do the same thing:

```python
squares = []
for n in range(5):
    squares.append(n * n)

squares = [n * n for n in range(5)]
```

## The shape

```
[  what I want     for item in collection     if condition  ]
[  n * n           for n in numbers           if n > 2      ]
```

The `if` part is optional and **filters** the items.

## Dictionaries and sets too

```python
{word: len(word) for word in words}      # dictionary
{word[0] for word in words}              # set
```

## Common mistakes

- Making them too clever. If it's hard to read, use a normal loop.
- Putting the `if` in the wrong place. A filter goes at the **end**.
- To choose between two values, use `x if test else y` at the **start**:
  `["even" if n % 2 == 0 else "odd" for n in numbers]`

## Your turn

1. In VS Code, open this lesson's folder in the Explorer on the left.
2. Open `lesson.py` and click ▷ to run it. Read the code next to its output, and do the
   **TRY IT** changes.
3. Open `exercises.py`, write your answers, and save the file.
4. Open `check.py` and click ▷ to test your answers. Fix and repeat until everything is ✅.
5. Compare your code with `solutions.py`. A different answer that passes is still right!

**Next:** [04_useful_functions/04_map_filter_lambda](../../04_useful_functions/04_map_filter_lambda/README.md)
