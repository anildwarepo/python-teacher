# Lesson 5.4: Inheritance

A class can be built **from another class**. The child gets everything the parent has, then
adds or changes things.

```python
class Animal:
    def __init__(self, name):
        self.name = name

    def describe(self):
        return f"I am {self.name}"

class Dog(Animal):                 # a Dog IS AN Animal
    def bark(self):                # something new
        return "Woof!"

rex = Dog("Rex")
rex.describe()                     # comes from Animal
rex.bark()                         # comes from Dog
```

## super(): use the parent's version

```python
class Puppy(Dog):
    def __init__(self, name, owner):
        super().__init__(name)     # let the parent set the name
        self.owner = owner         # then add our own part
```

## Overriding

If the child has a method with the same name, the child's version is used.

## "is a" or "has a"?

- A Dog **is an** Animal: use **inheritance**.
- A Car **has an** Engine: store the engine as an attribute. This is **composition**.

If "is a" sounds silly, don't inherit.

## Common mistakes

- Forgetting `super().__init__(...)`. Then the parent's attributes don't exist and you get an `AttributeError`.
- Copying the parent's code into the child instead of using `super()`.

## Your turn

1. In VS Code, open this lesson's folder in the Explorer on the left.
2. Open `lesson.py` and click ▷ to run it. Read the code next to its output, and do the
   **TRY IT** changes.
3. Open `exercises.py`, write your answers, and save the file.
4. Open `check.py` and click ▷ to test your answers. Fix and repeat until everything is ✅.
5. Compare your code with `solutions.py`. A different answer that passes is still right!

**Next:** [05_object_oriented/05_polymorphism](../../05_object_oriented/05_polymorphism/README.md)
