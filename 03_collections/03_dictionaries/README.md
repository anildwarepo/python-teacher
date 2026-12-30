# Lesson 3.3: Dictionaries

A **dictionary** stores **key: value** pairs. You look things up by key, not by position,
just like looking up a word to find its meaning.

```python
player = {"name": "Ana", "level": 5}
player["name"]           # "Ana"
player["level"] = 6      # change a value
player["coins"] = 100    # add a new pair
del player["coins"]      # remove a pair
"name" in player         # True (checks the keys)
```

## Missing keys

```python
player["age"]            # KeyError!
player.get("age")        # None
player.get("age", 0)     # 0, your own default
```

## Looping

```python
for key, value in player.items():
    print(key, value)
```

Also: `.keys()` and `.values()`.

## The counting pattern

```python
counts = {}
for letter in "banana":
    counts[letter] = counts.get(letter, 0) + 1
# {"b": 1, "a": 3, "n": 2}
```

## Common mistakes

- Keys are exact: `"Name"` and `"name"` are different.
- Each key appears only once. Storing it again replaces the old value.
- Lists can't be keys, because they can change. Strings, numbers and tuples can.

## Your turn

1. In VS Code, open this lesson's folder in the Explorer on the left.
2. Open `lesson.py` and click ▷ to run it. Read the code next to its output, and do the
   **TRY IT** changes.
3. Open `exercises.py`, write your answers, and save the file.
4. Open `check.py` and click ▷ to test your answers. Fix and repeat until everything is ✅.
5. Compare your code with `solutions.py`. A different answer that passes is still right!

**Next:** [03_collections/04_sets](../../03_collections/04_sets/README.md)
