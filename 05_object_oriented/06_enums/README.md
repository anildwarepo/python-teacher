# Lesson 5.6: Enums

An **enum** (short for *enumeration*) is a class for a **fixed set of choices**: days of the
week, directions, traffic light colours.

```python
from enum import Enum

class Light(Enum):
    RED = 1
    YELLOW = 2
    GREEN = 3

light = Light.RED
light.name          # "RED"
light.value         # 1
```

## Why not just use strings?

```python
if light == "gren":           # a typo! No error, it's just never true
if light == Light.GREN:       # AttributeError: Python catches the typo
```

## Useful things to know

```python
for light in Light:           # go through all the choices
    print(light.name)

Light(3)                      # Light.GREEN     find by value
Light["GREEN"]                # Light.GREEN     find by name
```

## Don't mix them up!

- `enumerate()` (lesson 4.2) is a **function** that numbers the items in a loop.
- `Enum` is a **class** for a fixed set of choices.

## Common mistakes

- Comparing with the plain value: `Light.RED == 1` is `False`. Use `Light.RED == Light.RED`, or `light.value == 1`.
- Trying to change one: `Light.RED = 5` is an `AttributeError`. They're meant to stay fixed.
- `Light(9)` is a `ValueError`, and `Light["PINK"]` is a `KeyError`.

## Your turn

1. In VS Code, open this lesson's folder in the Explorer on the left.
2. Open `lesson.py` and click ▷ to run it. Read the code next to its output, and do the
   **TRY IT** changes.
3. Open `exercises.py`, write your answers, and save the file.
4. Open `check.py` and click ▷ to test your answers. Fix and repeat until everything is ✅.
5. Compare your code with `solutions.py`. A different answer that passes is still right!

**Next:** [Module 5 practice](../practice.md): build real things with what you've learned
