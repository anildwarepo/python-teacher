# Lesson 3.6: Nested data

Real data is usually collections **inside** collections. The most common shape is a
**list of dictionaries**: each dictionary is one thing.

```python
students = [
    {"name": "Ana", "grades": [90, 85]},
    {"name": "Ben", "grades": [70, 88]},
]
students[0]["name"]          # "Ana"
students[0]["grades"][1]     # 85
```

**Read it one step at a time, from the left:**

1. `students` is a list
2. `students[0]` is the first dictionary
3. `students[0]["grades"]` is a list
4. `students[0]["grades"][1]` is a number

Websites, games and apps send data in this shape. You'll see it again in JSON (Module 6)
and data frames (Module 8).

## Which collection should I use?

| I need... | Use |
|---|---|
| things in order | list |
| fixed parts that belong together | tuple |
| to look things up by name | dictionary |
| no duplicates, or to compare groups | set |

## Common mistakes

- Using a number where a key is needed, or the other way around. Print `type(thing)` if you're lost.
- Trying to do it all in one long line. Use a variable for each step.

## Your turn

1. In VS Code, open this lesson's folder in the Explorer on the left.
2. Open `lesson.py` and click ▷ to run it. Read the code next to its output, and do the
   **TRY IT** changes.
3. Open `exercises.py`, write your answers, and save the file.
4. Open `check.py` and click ▷ to test your answers. Fix and repeat until everything is ✅.
5. Compare your code with `solutions.py`. A different answer that passes is still right!

**Next:** [03_collections/07_mutable_and_immutable](../../03_collections/07_mutable_and_immutable/README.md)
