# Lesson 6.3: JSON

**JSON** is the most popular way to save and share data. Games, websites and apps all use it.
It looks almost like Python dictionaries and lists:

```json
{
  "name": "Ana",
  "level": 5,
  "items": ["sword", "map"],
  "online": true
}
```

| | To or from a **file** | To or from a **string** |
|---|---|---|
| Save | `json.dump(data, file)` | `json.dumps(data)` |
| Load | `json.load(file)` | `json.loads(text)` |

The **s** at the end means **s**tring.

```python
import json
with open("save.json", "w", encoding="utf-8") as file:
    json.dump(player, file, indent=2)      # indent makes it easy to read
```

## JSON is not quite Python

- JSON has `true`, `false` and `null`. Python has `True`, `False` and `None`. The module converts them.
- JSON needs **double** quotes.
- Tuples come back as lists, and dictionary keys always come back as strings.
- Sets and your own classes can't be saved directly. Turn them into lists or dictionaries first.

## CSV or JSON?

CSV is good for simple tables. JSON is good for nested data.

## Common mistakes

- Mixing up `load` and `loads`.
- A comma after the last item in a JSON file. JSON doesn't allow it, and you'll get a `JSONDecodeError`.

## Your turn

1. In VS Code, open this lesson's folder in the Explorer on the left.
2. Open `lesson.py` and click ▷ to run it. Read the code next to its output, and do the
   **TRY IT** changes.
3. Open `exercises.py`, write your answers, and save the file.
4. Open `check.py` and click ▷ to test your answers. Fix and repeat until everything is ✅.
5. Compare your code with `solutions.py`. A different answer that passes is still right!

**Next:** [Module 6 practice](../practice.md): build real things with what you've learned
