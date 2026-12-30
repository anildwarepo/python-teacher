# Lesson 5.1: Classes and objects

A **class** is a blueprint. An **object** is a real thing built from it.
One cookie cutter (the class) can make many cookies (the objects).

```python
class Dog:
    def __init__(self, name, age):    # runs when a new dog is made
        self.name = name              # store it on this dog
        self.age = age

    def bark(self):                   # a method: something a dog can do
        return f"{self.name} says woof!"

rex = Dog("Rex", 3)      # make an object
rex.name                 # "Rex"      an attribute (data)
rex.bark()               # a method (action)
```

## What is `self`?

`self` means **"this particular object"**. When you write `rex.bark()`, Python fills in
`self` with `rex` for you. That's how one class can work for many dogs.

## Why use classes?

They keep the **data** and the **functions that use it** together. Instead of a loose
`name`, `health` and `take_damage()`, you have one `Player`.

By convention, class names use capitals: `Dog`, `BankAccount`.

## Common mistakes

- Forgetting `self` as the first parameter of a method.
- Writing `name = name` instead of `self.name = name`. Then nothing is stored!
- One underscore: it's `__init__`, with two on each side.
- `Dog` is the class. `Dog("Rex", 3)` makes an object.

## Your turn

1. In VS Code, open this lesson's folder in the Explorer on the left.
2. Open `lesson.py` and click ▷ to run it. Read the code next to its output, and do the
   **TRY IT** changes.
3. Open `exercises.py`, write your answers, and save the file.
4. Open `check.py` and click ▷ to test your answers. Fix and repeat until everything is ✅.
5. Compare your code with `solutions.py`. A different answer that passes is still right!

**Next:** [05_object_oriented/02_special_methods](../../05_object_oriented/02_special_methods/README.md)
