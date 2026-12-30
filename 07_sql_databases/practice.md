# Module 7 practice: SQL databases

These are real problems, described the way a customer would describe them. There's no code to
fill in: **you** decide how to build it. Use anything from this module and the ones before it.

## How to do it

1. In VS Code, right-click this module's folder (`07_sql_databases`) and choose **New File**. Name it
   `my_practice_1.py` for the first problem, `my_practice_2.py` for the second, and so on.
2. **Plan first.** Write the steps as comments, in plain English. Then write code under each one.
3. Build one small piece, run it with ▷, then add the next.
4. Test it against the "You're finished when" list.
5. When you're finished, or really stuck, compare with the `practice_solutions` folder. There are
   many right answers, so yours will look different.

**Before you code:** draw your tables on paper, with their columns and one example row. Remember to use
`?` for values, and to commit.

---

## 1. Music library

You want your own music app, with a database of songs.

**It should:**

- have one table for songs, with a title, an artist, the length in seconds and the number of plays
- start with at least 6 songs from 3 artists
- "play" a song by its title, which adds 1 to its plays
- show the top 3 most played songs
- show how many songs and how many minutes of music there are for each artist

**Example:**

```
Playing Night Drive...
Top songs:
  Night Drive by Nova (3 plays)
  Blue Sky by Nova (1 plays)
  Paper Boats by The Kites (0 plays)
Artists:
  Nova: 2 songs, 7.1 minutes
```

**Hints:** `SET plays = plays + 1` (lesson 7.3), and `GROUP BY` (lesson 7.2).

**You're finished when:**

- [ ] playing a song that doesn't exist gives a message (look at `rowcount`)
- [ ] the counting is done by SQL, not by a Python loop

**Go further:** make a playlist of random songs with `ORDER BY RANDOM()`.

---

## 2. Pocket money tracker

Where does all your money go? Build a tracker to find out.

**It should:**

- store each payment in a database **file**, with a date, a category, a note and an amount. Money you
  get is positive, and money you spend is negative.
- show a menu: add, balance, spending by category, quit
- refuse an amount that isn't a number
- show the category where you spent the most first

**Example:**

```
1. Add  2. Balance  3. Spending  4. Quit
Choose: 3
  snacks: $7.50
  games: $5.00
Choose: 2
Balance: $7.50
```

**Hints:** `SUM(amount)` gives the balance. It gives `None` if there are no rows! Which `WHERE` finds only the
spending?

**You're finished when:**

- [ ] the data is still there after a restart
- [ ] the balance of an empty database is $0.00
- [ ] pocket money doesn't appear in the spending report

**Go further:** warn yourself when the balance goes below $5.

---

## 3. Sports club

A sports club has teams, and every player belongs to one team. The secretary has it all on paper.

**It should:**

- use **two** tables, teams and players, linked with an id
- have at least 3 teams, and one of them should have no players yet
- list every player with the **name** of their team
- show how many players each team has, including the empty team
- move a player to another team
- refuse to add a player to a team that doesn't exist

**Example:**

```
Ana plays for Hawks
Ben plays for Hawks
Cy plays for Sharks
Hawks: 2 players
Sharks: 1 players
Wolves: 0 players
Moved Ben to Wolves
```

**Hints:** `LEFT JOIN` and what to count are in lesson 7.4. SQLite only checks the links if you run
`PRAGMA foreign_keys = ON` first.

**You're finished when:**

- [ ] the empty team shows 0, not 1
- [ ] each team name is stored in only one place

**Go further:** add a table of matches, and work out how many each team has won.

---

**Next:** [08_data_frames](../08_data_frames/README.md)
