# Lesson 5.5: Polymorphism

A long word for a simple idea: **different objects can answer the same message in their own
way.** If you say "make a sound" to a dog and a cat, you get different sounds.

```python
for shape in [Square(4), Circle(3)]:
    print(shape.area())       # each shape knows its own formula
```

The loop doesn't care what kind of shape it has. You can add a `Triangle` later **without
changing the loop**.

## Without polymorphism

```python
if shape.kind == "square":
    ...
elif shape.kind == "circle":      # a new branch for every new shape
    ...
```

## Abstract classes: a promise

An abstract class says "every child must have this method". Python refuses to create an
object that breaks the promise.

```python
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        ...
```

## The four big ideas of object-oriented programming

1. **Encapsulation**: an object protects its own data (lesson 5.3)
2. **Inheritance**: build a class from another class (lesson 5.4)
3. **Polymorphism**: same message, different behaviour (this lesson)
4. **Abstraction**: show what something does, hide how it does it

## Common mistakes

- Giving the methods different names (`get_area` and `area`). The names must match.
- Trying to create the abstract class itself: `Shape()` is a `TypeError`.

## Your turn

1. In VS Code, open this lesson's folder in the Explorer on the left.
2. Open `lesson.py` and click ▷ to run it. Read the code next to its output, and do the
   **TRY IT** changes.
3. Open `exercises.py`, write your answers, and save the file.
4. Open `check.py` and click ▷ to test your answers. Fix and repeat until everything is ✅.
5. Compare your code with `solutions.py`. A different answer that passes is still right!

**Next:** [05_object_oriented/06_enums](../../05_object_oriented/06_enums/README.md)
