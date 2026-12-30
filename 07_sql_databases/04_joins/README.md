# Lesson 7.4: Joining tables

Good databases store each fact **once**. If Ana reads 10 books, we don't want to store her name
10 times. So we use two tables and link them with ids:

```
readers                 books
id | name               id | title        | reader_id
1  | Ana                1  | Holes        | 1
2  | Ben                2  | Wonder       | 1
3  | Cy                 3  | The Hobbit   | 2
```

`reader_id` is a **foreign key**: it points to a row in another table.

## JOIN puts them back together

```sql
SELECT readers.name, books.title
FROM books
JOIN readers ON books.reader_id = readers.id
```

Result: `(Ana, Holes)`, `(Ana, Wonder)`, `(Ben, The Hobbit)`

`ON` says **how the tables are linked**. Write `table.column` so that it's clear which table you mean.

## JOIN or LEFT JOIN?

- `JOIN` only shows rows that match. Cy has no books, so Cy is missing.
- `LEFT JOIN` keeps every row from the first table, and fills the gaps with `NULL` (Python's `None`).

## Common mistakes

- Forgetting `ON`. You'd get every possible pair of rows.
- Writing just `id` when both tables have an `id` column (`ambiguous column name`).
- With `LEFT JOIN`, use `COUNT(books.id)`, not `COUNT(*)`, so that a reader with no books counts as 0.

## Your turn

1. In VS Code, open this lesson's folder in the Explorer on the left.
2. Open `lesson.py` and click ▷ to run it. Read the code next to its output, and do the
   **TRY IT** changes.
3. Open `exercises.py`, write your answers, and save the file.
4. Open `check.py` and click ▷ to test your answers. Fix and repeat until everything is ✅.
5. Compare your code with `solutions.py`. A different answer that passes is still right!

**Next:** [Module 7 practice](../practice.md): build real things with what you've learned
