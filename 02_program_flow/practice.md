# Module 2 practice: Program flow

These are real problems, described the way a customer would describe them. There's no code to
fill in: **you** decide how to build it. Use anything from this module and the ones before it.

## How to do it

1. In VS Code, right-click this module's folder (`02_program_flow`) and choose **New File**. Name it
   `my_practice_1.py` for the first problem, `my_practice_2.py` for the second, and so on.
2. **Plan first.** Write the steps as comments, in plain English. Then write code under each one.
3. Build one small piece, run it with ▷, then add the next.
4. Test it against the "You're finished when" list.
5. When you're finished, or really stuck, compare with the `practice_solutions` folder. There are
   many right answers, so yours will look different.

---

## 1. Cinema ticket machine

A cinema wants a machine that sells tickets to groups.

| Age | Price |
|---|---|
| under 5 | free |
| 5 to 17 | $8 |
| 18 to 64 | $12 |
| 65 and over | $7 |

**It should:**

- ask how many people are in the group, then ask for each person's age
- show the price of each ticket
- take 10% off the total for groups of 4 or more
- ask again, without crashing, if someone types something that isn't a whole number

**Example:**

```
How many people? 2
Age of person 1? ten
Please type a whole number.
Age of person 1? 10
  Ticket: $8
Age of person 2? 40
  Ticket: $12
Total: $20.00
```

**Plan it:** which jobs could be functions? Try one that asks for a number, one that finds the
price for an age, and `main()`.

**Hints:** lesson 2.5 has a pattern for asking until the answer is good.

**You're finished when:**

- [ ] typing `ten` doesn't crash it
- [ ] ages 4, 5, 17, 18, 64 and 65 all give the right price
- [ ] a group of 4 adults pays $43.20

**Go further:** refuse negative ages and groups of 0.

---

## 2. Savings planner

Someone wants to buy a bike, and saves the same amount every week. When can they buy it?

**It should:**

- ask for the price, how much they have now, and how much they save each week
- print the total at the end of every week until they can afford it
- say how many weeks it takes
- print a helpful message if they save 0 or less each week, because the loop would never end

**Example:**

```
Price? 100
How much do you have now? 40
Savings each week? 25
Week 1: $65.00
Week 2: $90.00
Week 3: $115.00
You can buy it after 3 weeks, with $15.00 left over.
```

**Hints:** you don't know how many times it will repeat. Which kind of loop is that? (lesson 2.2)

**You're finished when:**

- [ ] someone who already has enough is told they can buy it now
- [ ] saving 0 each week gives a message, not an endless loop

**Go further:** add $20 of birthday money every 10th week.

---

## 3. Password checker

A website wants to stop people from choosing weak passwords.

A strong password has **at least 8 characters**, **a number**, and **a capital letter**.

**It should:**

- keep asking until the password is strong
- list **everything** that's wrong each time, not just the first problem
- say how many tries it took

**Example:**

```
Choose a password: cat
  - Use at least 8 characters
  - Add a number
  - Add a capital letter
Choose a password: Elephant7
Strong password! That took 2 tries.
```

(Don't type a real password into practice programs.)

**Plan it:** write `has_number(password)` and `has_capital(password)`, which return True or False.

**Hints:** loop through the letters, and use `in` with a string of all the digits (lesson 2.2).

**You're finished when:**

- [ ] `elephant7` only complains about the capital letter
- [ ] an empty password doesn't crash it

**Go further:** also refuse any password that contains the word "password".

---

**Next:** [03_collections/01_lists](../03_collections/01_lists/README.md)
