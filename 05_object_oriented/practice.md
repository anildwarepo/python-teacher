# Module 5 practice: Object-oriented programming

These are real problems, described the way a customer would describe them. There's no code to
fill in: **you** decide how to build it. Use anything from this module and the ones before it.

## How to do it

1. In VS Code, right-click this module's folder (`05_object_oriented`) and choose **New File**. Name it
   `my_practice_1.py` for the first problem, `my_practice_2.py` for the second, and so on.
2. **Plan first.** Write the steps as comments, in plain English. Then write code under each one.
3. Build one small piece, run it with ▷, then add the next.
4. Test it against the "You're finished when" list.
5. When you're finished, or really stuck, compare with the `practice_solutions` folder. There are
   many right answers, so yours will look different.

**Before you code:** underline the **nouns** in the description, because they often become classes or
attributes. The **verbs** often become methods.

---

## 1. Virtual pet

A game company wants a pet that lives on your screen.

**It should:**

- have a `Pet` class with a name, a hunger and a happiness, both from 0 to 10
- let you feed it (less hungry), play with it (happier, but hungrier), and wait (hungrier and sadder)
- **never** let hunger or happiness go outside 0 to 10
- have a mood that is worked out from the numbers: starving, sad, okay or happy
- show the pet nicely when you print it
- let the player choose what to do in a menu

**Example:**

```
Pixel is okay (hunger 5, happiness 5)
1. Feed  2. Play  3. Wait  4. Quit
Choose: 2
Pixel is happy (hunger 6, happiness 8)
```

**Hints:** `__str__` is in lesson 5.2, and `@property` for the mood is in lesson 5.3.

**You're finished when:**

- [ ] feeding it 20 times leaves hunger at 0, not below
- [ ] no code outside the class changes hunger or happiness directly

**Go further:** make a `Cat` and a `Dragon` that inherit from `Pet` and play in their own way.

---

## 2. Food delivery app

A pizza shop wants to take orders with an app.

**It should:**

- have a `MenuItem` with a name and a price
- have an `Order` with a customer name, a list of items and a status
- have a status that can only be: placed, cooking, on the way, delivered
- move to the next status with one method, and refuse to go past delivered
- refuse new items once cooking has started
- work out the total, with free delivery from $20 and $3 delivery below that

**Example:**

```
Order for Maya: 2 items, $17.00, PLACED
  Pizza $9.50
  Pasta $4.50
Status is now COOKING
Refused: the kitchen has already started
```

**Hints:** lesson 5.6 is about fixed sets of choices. An order **has** items, so is that inheritance
or composition? (lesson 5.4)

**You're finished when:**

- [ ] `len(order)` gives the number of items
- [ ] adding an item during cooking raises an error that your program catches
- [ ] an order of exactly $20 has free delivery

**Go further:** add a `Deal` that is a `MenuItem` made of several items at 20% off.

---

## 3. School alerts

When school closes because of snow, the office must tell everyone. Some families want an email,
some a text message, and some a notification in the app.

**It should:**

- have a parent class that promises that every kind of alert can `send(message)`
- have three children: email, text message and app. They only **print** what they would send.
- shorten text messages to 30 characters, ending in `...`
- send one message to a mixed list of families with **one loop and no `if`**

**Example:**

```
EMAIL to ana@example.com: Dear family, School is closed tomorrow because of heavy snow.
TEXT to 555-0101: School is closed tomorrow b...
APP to user 42: [!] School is closed tomorrow because of heavy snow.
Sent 3 alerts
```

**Hints:** this is polymorphism. Lesson 5.5 shows how to make the promise with `ABC`.

**You're finished when:**

- [ ] the loop doesn't check which kind of alert it has
- [ ] you can add a fourth kind without changing the loop

**Go further:** count how many alerts of each kind were sent.

---

**Next:** [06_files_and_json/01_text_files](../06_files_and_json/01_text_files/README.md)
