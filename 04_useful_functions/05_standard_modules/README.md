# Lesson 4.5: The standard library

Python comes with hundreds of ready-made modules. Use `import` to get them.

| Module | For | Examples |
|---|---|---|
| `random` | games, shuffling | `randint(1, 6)`, `choice(list)`, `shuffle(list)` |
| `math` | maths | `sqrt(16)`, `pi`, `ceil(2.1)`, `floor(2.9)` |
| `datetime` | dates | `date.today()`, `date(2026, 12, 25)` |
| `collections` | smart containers | `Counter(list)`, `defaultdict(list)` |
| `statistics` | averages | `mean(list)`, `median(list)` |
| `time` | waiting | `sleep(1)` |

```python
import random                     # then random.choice(...)
from collections import Counter   # then Counter(...)
```

## Repeatable randomness

`random.seed(1)` makes the "random" numbers the same every time. It's very handy for testing.

## Common mistakes

- Naming your own file `random.py`. Python would import *your* file.
- `random.randint(1, 6)` **includes** 6, unlike `range`.
- `random.shuffle(cards)` changes the list and returns `None`.

## Your turn

1. In VS Code, open this lesson's folder in the Explorer on the left.
2. Open `lesson.py` and click ▷ to run it. Read the code next to its output, and do the
   **TRY IT** changes.
3. Open `exercises.py`, write your answers, and save the file.
4. Open `check.py` and click ▷ to test your answers. Fix and repeat until everything is ✅.
5. Compare your code with `solutions.py`. A different answer that passes is still right!

**Next:** [Module 4 practice](../practice.md): build real things with what you've learned
