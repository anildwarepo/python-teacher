# Lesson 3.7: Mutable and immutable

**Mutable** means "can be changed after it's made". **Immutable** means it can't.

| Mutable | Immutable |
|---|---|
| `list`, `dict`, `set` | `int`, `float`, `bool`, `str`, `tuple` |
| your own objects (Module 5), normally | `None` |

## Names are labels, not boxes

In lesson 1.1 we said a variable is like a labelled box. Here is a better picture: a variable is
a **label tied to a value**. Two labels can be tied to the same value.

```python
a = [1, 2]
b = a              # a second label on the SAME list
b.append(3)
print(a)           # [1, 2, 3]   a sees the change too!
```

With immutable values this can't surprise you, because nobody can change the value.
`x = x + 1` makes a **new** number and moves the label `x` to it.

## Equal or the same thing?

- `a == b` asks: do they have the same **contents**?
- `a is b` asks: are they the very **same object**?

Use `==` nearly always. Use `is` for `None`: `if name is None:`

## Functions can change your lists

```python
def add_bonus(scores):
    scores.append(100)      # changes the caller's list!
```

If a function shouldn't change the original, make a new list: `return scores + [100]`.

## The famous trap: a mutable default

```python
def add(item, items=[]):    # this list is made ONCE and shared by every call
    items.append(item)
    return items

def add(item, items=None):  # the right way
    if items is None:
        items = []          # a new list for each call
    items.append(item)
    return items
```

## Copies

- `items.copy()` copies the outside only (a **shallow** copy). Lists inside it are still shared.
- `copy.deepcopy(items)` copies everything, all the way down. Use it for grids and nested data.

## Common mistakes

- Thinking that `b = a` makes a copy.
- Using `.copy()` on a grid, then changing a row and finding that both grids changed.
- Writing `items = []` inside a function to empty the caller's list. It only moves the label.
  Use `items.clear()`.

## Your turn

1. In VS Code, open this lesson's folder in the Explorer on the left.
2. Open `lesson.py` and click ▷ to run it. Read the code next to its output, and do the
   **TRY IT** changes.
3. Open `exercises.py`, write your answers, and save the file.
4. Open `check.py` and click ▷ to test your answers. Fix and repeat until everything is ✅.
5. Compare your code with `solutions.py`. A different answer that passes is still right!

**Next:** [Module 3 practice](../practice.md): build real things with what you've learned
