# Module 3 practice: Collections

These are real problems, described the way a customer would describe them. There's no code to
fill in: **you** decide how to build it. Use anything from this module and the ones before it.

## How to do it

1. In VS Code, right-click this module's folder (`03_collections`) and choose **New File**. Name it
   `my_practice_1.py` for the first problem, `my_practice_2.py` for the second, and so on.
2. **Plan first.** Write the steps as comments, in plain English. Then write code under each one.
3. Build one small piece, run it with ▷, then add the next.
4. Test it against the "You're finished when" list.
5. When you're finished, or really stuck, compare with the `practice_solutions` folder. There are
   many right answers, so yours will look different.

---

## 1. School shop stock

The school shop keeps running out of things without noticing. Build a program that keeps track
of what's on the shelves.

**It should:**

- start with a few items and how many there are of each
- show a menu: show stock, sell, restock, quit
- refuse to sell an item that doesn't exist, or more than there are
- warn the shopkeeper when there are 3 or fewer of something left

**Example:**

```
1. Show stock  2. Sell  3. Restock  4. Quit
Choose: 2
Item? pencil
How many? 8
Sold 8 pencil.
Warning: only 2 left!
```

**Hints:** you look items up by name, so which collection fits best? (See the table in lesson 3.6.)

**You're finished when:**

- [ ] stock can never go below 0
- [ ] an unknown item gives a message, not a `KeyError`
- [ ] restocking a brand new item adds it to the shop

**Go further:** store a price for each item too, and show how much money was made at the end.

---

## 2. Class vote

Your class is voting on where to go for a trip. Some people voted twice!

**It should:**

- store the votes as a list of (name, place) pairs. Make up at least 8, with 2 repeated names.
- count only the **first** vote from each person, and say whose extra votes were ignored
- print the votes and the percentage for each place
- announce the winner

**Example:**

```
Ignored an extra vote from Ana
Ignored an extra vote from Ben
zoo: 3 votes (50%)
beach: 2 votes (33%)
museum: 1 votes (17%)
The winner is: zoo
```

**Hints:** a set is good for remembering who has voted. Lesson 3.3 has the counting pattern.

**You're finished when:**

- [ ] the number of votes counted equals the number of different people
- [ ] changing the votes changes the winner

**Go further:** handle a tie by announcing all of the winners.

---

## 3. Theatre seats

A small theatre has 4 rows of 6 seats. Build the booking system.

**It should:**

- show the seats, with `.` for free and `X` for taken, and with row and seat numbers
- let the user book a seat by typing a row and a seat number. People count from 1!
- refuse seats that are taken or don't exist
- show how many seats are free after each booking
- stop when the user types 0 for the row, or when the theatre is full

**Example:**

```
    1 2 3 4 5 6
 1  . . . . . .
 2  . . X . . .
 3  . . . . . .
 4  . . . . . .
23 seats free
Row (0 to stop)? 2
Seat? 3
Sorry, that seat is taken.
```

**Hints:** lesson 3.5 shows how to make a grid safely. Python counts from 0, but your user doesn't.

**You're finished when:**

- [ ] booking one seat changes only that seat, not the whole column
- [ ] row 9 gives a message, not an `IndexError`

**Go further:** book several seats next to each other in one go.

---

**Next:** [04_useful_functions/01_sorting](../04_useful_functions/01_sorting/README.md)
