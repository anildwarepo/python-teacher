# Module 8 practice: Data frames

These are real problems, described the way a customer would describe them. There's no code to
fill in: **you** decide how to build it. Use anything from this module and the ones before it.

## How to do it

1. In VS Code, right-click this module's folder (`08_data_frames`) and choose **New File**. Name it
   `my_practice_1.py` for the first problem, `my_practice_2.py` for the second, and so on.
2. **Plan first.** Write the steps as comments, in plain English. Then write code under each one.
3. Build one small piece, run it with ▷, then add the next.
4. Test it against the "You're finished when" list.
5. When you're finished, or really stuck, compare with the `practice_solutions` folder. There are
   many right answers, so yours will look different.

**Before you code:** always look at new data first, with `.head()`, `.info()` and `.describe()`. You'll need
NumPy and pandas, as you did for the lessons.

---

## 1. Weather reporter

A TV weather reporter has a week of measurements from three cities in [weather.csv](weather.csv), with the
columns `city`, `day`, `high` and `low` (in Celsius) and `rain` (in mm).

**It should:**

- print the hottest day of the week, with its city and temperature
- print the average high and the total rain for each city
- add a column for the difference between the high and the low, and show the 3 biggest
- print how many days had no rain at all in each city

**Hints:** `.idxmax()` gives the label of the row with the biggest value, and `.loc` gets that row
(lessons 8.2 and 8.3).

**You're finished when:**

- [ ] the hottest day is Fri in Cairo, at 36 degrees
- [ ] you used no loops to do the maths

**Go further:** add a column with the highs in Fahrenheit.

---

## 2. School shop, the quick way

In Module 6 you wrote a report about [sales.csv](../06_files_and_json/sales.csv) with loops and
dictionaries. Do it again with pandas.

**It should:**

- load the same file
- add a `money` column
- print the total, the best day, and the quantity and money for each item, best earner first
- print the busiest day for each item (the day when the most were sold)

**Hints:** `groupby` with `.sum()` can add up two columns at once, if you choose them with double brackets.

**You're finished when:**

- [ ] the total is still $83.50 and the best day is still Fri
- [ ] you counted the lines of both programs. Which one is shorter?

**Go further:** find what share of the money each item made, as a percentage.

---

## 3. Athlete awards

The organisers of a competition have [athletes.csv](athletes.csv), the file from the lessons, but some data
is missing. They want a clean file for the awards night.

**It should:**

- print the names of the athletes with missing points, then leave those rows out
- make a second table with a coach for each sport (make up the names), and join the two
- give each athlete an award: gold for 60 points or more, silver for 45 or more, otherwise bronze
- print the best athlete in each sport
- save the name, sport, coach, points and award to a new CSV file, highest points first

**Hints:** `.isna()` finds missing values, `.dropna()` removes those rows, and `.merge()` joins tables. For the
award, write a normal function and use it on a whole column: `df["points"].apply(my_function)`.

**You're finished when:**

- [ ] Finn is reported as missing, and isn't in the new file
- [ ] the first row of the new file is Gia, with a gold award
- [ ] the file has no extra column of row numbers

**Go further:** count the awards for each country.

---

**Next:** [09_projects](../09_projects/README.md)
