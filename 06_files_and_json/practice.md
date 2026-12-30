# Module 6 practice: Files and JSON

These are real problems, described the way a customer would describe them. There's no code to
fill in: **you** decide how to build it. Use anything from this module and the ones before it.

## How to do it

1. In VS Code, right-click this module's folder (`06_files_and_json`) and choose **New File**. Name it
   `my_practice_1.py` for the first problem, `my_practice_2.py` for the second, and so on.
2. **Plan first.** Write the steps as comments, in plain English. Then write code under each one.
3. Build one small piece, run it with ▷, then add the next.
4. Test it against the "You're finished when" list.
5. When you're finished, or really stuck, compare with the `practice_solutions` folder. There are
   many right answers, so yours will look different.

**Keep your files tidy:** save anything your programs create in a folder called `output`, as the
lessons do. Use `Path(__file__).parent` so that your files are always found.

---

## 1. Secret diary

You want a diary that remembers what you wrote, even after you close the program.

**It should:**

- show a menu: write, read, search, quit
- add each new entry to a text file, with today's date in front
- show all the entries, with numbers
- search for a word, ignoring capitals, and show only the entries that contain it

**Example:**

```
1. Write  2. Read  3. Search  4. Quit
Choose: 3
Search for? pizza
2026-03-14: Had PIZZA with Ben
```

**Hints:** which mode adds to a file without erasing it? (lesson 6.1) What happens the first time you
run it, when there's no file yet?

**You're finished when:**

- [ ] old entries are still there after you restart
- [ ] choosing Read before writing anything doesn't crash it

**Go further:** show how many entries you wrote in each month.

---

## 2. School shop report

The school shop recorded every sale last week in [sales.csv](sales.csv), in this folder. It has the
columns `day`, `item`, `quantity` and `price`. The head teacher wants a summary.

**It should:**

- read `sales.csv`
- print the total money made, and the day that made the most
- print the quantity sold and the money made for each item, with the best earner first
- save that table as a new CSV file that opens in a spreadsheet

**Example** (these are the real answers for the file):

```
Total: $83.50
Best day: Fri ($30.00)
juice     15 sold  $30.00
...
```

**Hints:** `csv.DictReader` gives you text, so convert it. The money for one row is quantity times price.

**You're finished when:**

- [ ] your total is $83.50
- [ ] the money for all the items adds up to the same total
- [ ] the new file opens in a spreadsheet, with headings

**Go further:** ask the user for a day, and show the report for that day only.

---

## 3. Contact book

Your phone broke, and you lost everyone's number. Build a contact book with a backup.

**It should:**

- save contacts in a JSON file. Each one has a name, a phone number and a **list** of hobbies.
- let you add, find, delete and list contacts
- find a contact when only part of the name is typed, so `an` finds `Ana` and `Dan`
- save after every change

**Example:**

```
1. List  2. Add  3. Find  4. Delete  5. Quit
Choose: 3
Name? an
Ana: 555-0101 (chess, soccer)
Dan: 555-0102 (drawing)
```

(Use made-up phone numbers.)

**Hints:** the load, change, save pattern is in the last exercise of lesson 6.3. `"a, b".split(", ")` makes a list.

**You're finished when:**

- [ ] everything is still there after a restart
- [ ] deleting someone who isn't there gives a message, not a crash
- [ ] you opened the JSON file and could read it

**Go further:** find everyone who has a certain hobby.

---

**Next:** [07_sql_databases/01_first_database](../07_sql_databases/01_first_database/README.md)
