# Lesson 7.2: Asking questions with SELECT

A **query** is a question. Read it like a sentence:

```sql
SELECT name, price        -- which columns?
FROM games                -- which table?
WHERE price < 30          -- which rows?
ORDER BY price DESC       -- in what order? (DESC = biggest first)
LIMIT 3                   -- how many?
```

The parts must be in **this order**. Only `SELECT` and `FROM` are always needed here.

## WHERE

`=`, `!=`, `<`, `>`, `AND`, `OR`, `BETWEEN 10 AND 20`, `IN ('a', 'b')`

`LIKE 'M%'` means "starts with M". The `%` stands for any letters.

## Summaries

`COUNT(*)`, `SUM(price)`, `AVG(price)`, `MIN(price)`, `MAX(price)`

```sql
SELECT genre, COUNT(*), AVG(price)
FROM games
GROUP BY genre            -- one result row for each genre
HAVING COUNT(*) > 1       -- filter the groups
```

`WHERE` filters **rows** before grouping. `HAVING` filters **groups** afterwards.

## Common mistakes

- SQL uses **one** `=`, not `==`.
- Text goes in **single** quotes: `'puzzle'`.
- `WHERE` comes before `ORDER BY`.

## Your turn

1. In VS Code, open this lesson's folder in the Explorer on the left.
2. Open `lesson.py` and click ▷ to run it. Read the code next to its output, and do the
   **TRY IT** changes.
3. Open `exercises.py`, write your answers, and save the file.
4. Open `check.py` and click ▷ to test your answers. Fix and repeat until everything is ✅.
5. Compare your code with `solutions.py`. A different answer that passes is still right!

**Next:** [07_sql_databases/03_changing_data](../../07_sql_databases/03_changing_data/README.md)
