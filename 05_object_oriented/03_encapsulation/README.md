# Lesson 5.3: Encapsulation

**Encapsulation** means an object looks after its own data. You use a vending machine by
pressing buttons, not by reaching inside. Methods are the buttons.

```python
class BankAccount:
    def __init__(self):
        self._balance = 0            # _ means "private, please don't touch"

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self._balance += amount

    @property
    def balance(self):               # read it like an attribute
        return self._balance
```

```python
account.deposit(50)      # goes through the rules
account.balance          # 50   (no brackets needed!)
account.balance = 1000   # AttributeError: you can only read it
```

- The underscore is a **promise between programmers**. Python doesn't enforce it.
- `@property` turns a method into something you read like an attribute.
- A **setter** lets you check new values before you store them. See `lesson.py`.

## Why bother?

If all changes go through methods, bad data can't sneak in. And when something goes wrong,
you know exactly where to look.

## Common mistakes

- Putting brackets after a property: `account.balance()` is an error.
- Giving the property the same name as the stored value. Use `balance` and `_balance`,
  or it will call itself forever (`RecursionError`).

## Your turn

1. In VS Code, open this lesson's folder in the Explorer on the left.
2. Open `lesson.py` and click ▷ to run it. Read the code next to its output, and do the
   **TRY IT** changes.
3. Open `exercises.py`, write your answers, and save the file.
4. Open `check.py` and click ▷ to test your answers. Fix and repeat until everything is ✅.
5. Compare your code with `solutions.py`. A different answer that passes is still right!

**Next:** [05_object_oriented/04_inheritance](../../05_object_oriented/04_inheritance/README.md)
