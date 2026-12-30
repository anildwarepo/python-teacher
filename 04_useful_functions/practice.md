# Module 4 practice: Useful functions

These are real problems, described the way a customer would describe them. There's no code to
fill in: **you** decide how to build it. Use anything from this module and the ones before it.

## How to do it

1. In VS Code, right-click this module's folder (`04_useful_functions`) and choose **New File**. Name it
   `my_practice_1.py` for the first problem, `my_practice_2.py` for the second, and so on.
2. **Plan first.** Write the steps as comments, in plain English. Then write code under each one.
3. Build one small piece, run it with ▷, then add the next.
4. Test it against the "You're finished when" list.
5. When you're finished, or really stuck, compare with the `practice_solutions` folder. There are
   many right answers, so yours will look different.

---

## 1. Sports day leaderboard

The sports teacher has two lists: the names of the runners, and their times in seconds for the
100 metres, in the same order. They need results they can put on the wall.

**It should:**

- start with two lists that you make up, with at least 6 runners and one tie
- rank the runners, fastest first. If two are tied, put them in alphabetical order.
- print the place, name and time in neat columns
- print the average time, and the names of everyone who beat it

**Example:**

```
1. Cy     13.9
2. Ana    14.2
3. Eva    14.2
...
Average: 14.9
Faster than average: Cy, Ana, Eva
```

**Hints:** `zip`, `sorted` with a key that uses two things, `enumerate`, and a comprehension.
Lessons 4.1 to 4.3 have one of each.

**You're finished when:**

- [ ] the fastest runner (the **smallest** time) is first
- [ ] the tied runners are in alphabetical order

**Go further:** show how far each runner was behind the winner.

---

## 2. Message detective

An author wants to know which words they use too much.

**It should:**

- take a paragraph of text. Paste in a song, a story or your own homework.
- ignore capitals and punctuation, so that `Dog,` and `dog` count as the same word
- print the number of words, the number of **different** words, and the longest word
- print the 3 most common words that have more than 3 letters

**Example:**

```
Words: 24
Different words: 17
Longest word: adventure
Most common:
  dragon: 4
  castle: 3
  knight: 2
```

**Hints:** `Counter` (lesson 4.5). To remove punctuation, look at `.strip()`: it can take the
characters to remove, as in `word.strip(".,!?")`.

**You're finished when:**

- [ ] `Dragon!` and `dragon` are counted together
- [ ] short words such as "the" aren't in the most common list

**Go further:** draw a bar of `#` symbols next to each common word.

---

## 3. Homework planner

You have homework in five subjects, and you keep forgetting what's due.

**It should:**

- store a list of tasks, each with a subject, a due date and the minutes it will take
- show them in order of due date, with how many days are left
- mark the ones that are late, and the ones that are due today or tomorrow
- print the total time needed for the tasks that aren't late

**Example:**

```
LATE   History   was due 2 days ago
SOON   Maths     1 days left, 30 min
       Science   5 days left, 60 min
Time needed: 90 minutes
```

**Hints:** `date.today()` and subtracting dates (lesson 4.5). To have test data that never goes out of
date, make the due dates with `date.today() + timedelta(days=5)`.

**You're finished when:**

- [ ] the most urgent task is at the top
- [ ] the total time doesn't include late tasks

**Go further:** pick a random task to start with, but only from the ones that are due soon.

---

**Next:** [05_object_oriented/01_classes_and_objects](../05_object_oriented/01_classes_and_objects/README.md)
