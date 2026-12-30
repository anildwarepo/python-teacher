# Module 1 practice: Basics

These are real problems, described the way a customer would describe them. There's no code to
fill in: **you** decide how to build it. Use anything from this module and the ones before it.

## How to do it

1. In VS Code, right-click this module's folder (`01_basics`) and choose **New File**. Name it
   `my_practice_1.py` for the first problem, `my_practice_2.py` for the second, and so on.
2. **Plan first.** Write the steps as comments, in plain English. Then write code under each one.
3. Build one small piece, run it with ▷, then add the next.
4. Test it against the "You're finished when" list.
5. When you're finished, or really stuck, compare with the `practice_solutions` folder. There are
   many right answers, so yours will look different.

---

## 1. Snack stand receipt

Your school is running a snack stand. The helpers work out every price in their heads and keep
making mistakes. Write a program that makes a receipt for them.

**It should:**

- ask for the name of the snack, the price of one, and how many the customer wants
- work out the subtotal, then 10% tax, then the total
- print a neat receipt with two decimal places for all the money

**Example** (the parts after each `?` are typed by the user):

```
Snack? popcorn
Price of one? 2.50
How many? 3

--- RECEIPT ---
Popcorn x 3
Subtotal: $7.50
Tax:      $0.75
Total:    $8.25
```

**Hints:** lesson 1.5 for input and decimal places, lesson 1.3 for the capital letter.

**You're finished when:**

- [ ] a price of 2.50 works, not just whole numbers
- [ ] the snack starts with a capital letter, however it was typed
- [ ] you checked one total with a calculator

**Go further:** ask how much the customer paid, and print the change.

---

## 2. Road trip planner

A family is driving to the beach. They want to know how long it will take and what the fuel
will cost.

**It should:**

- ask for the distance in km, the average speed in km per hour, and the fuel cost for each 100 km
- print the time in **hours and minutes**, not as a decimal
- print the fuel cost, and the cost for each person if 4 people share it

**Example:**

```
Distance in km? 210
Average speed in km per hour? 80
Fuel cost for 100 km? 12
The trip takes 2 hours and 38 minutes.
Fuel costs $25.20, or $6.30 each for 4 people.
```

**Hints:** time is distance divided by speed. Turn it into minutes first, then use `//` and `%`
(lesson 1.4). `round()` gives a whole number of minutes.

**You're finished when:**

- [ ] 210 km at 80 km per hour gives 2 hours and 38 minutes
- [ ] 100 km at 100 km per hour gives 1 hours and 0 minutes

**Go further:** ask how many people are sharing the cost.

---

## 3. Username maker

A school needs a username for each new student. They all follow the same rule: the first letter
of the first name, then the whole last name, then the last two digits of the birth year, all in
lowercase.

**It should:**

- ask for the first name, last name and birth year
- ignore extra spaces and strange capitals in what was typed
- print the full name neatly, the username, and how many characters the username has

**Example:**

```
First name?   aDA
Last name? LOVELACE
Birth year? 2013
Welcome, Ada Lovelace!
Your username is alovelace13 (11 characters)
```

**Hints:** strings have positions and slices (lesson 1.3). Does the birth year need to be a number?

**You're finished when:**

- [ ] extra spaces before a name don't break it
- [ ] the username has no capital letters

**Go further:** also make a starter password: the last name backwards, followed by an exclamation mark.

---

**Next:** [02_program_flow/01_if_else](../02_program_flow/01_if_else/README.md)
