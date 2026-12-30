# Lesson 7.3: Changing data

Almost every app does four things with data. Together they're called **CRUD**:

| Letter | Meaning | SQL |
|---|---|---|
| C | Create | `INSERT INTO tasks (title) VALUES (?)` |
| R | Read | `SELECT * FROM tasks` |
| U | Update | `UPDATE tasks SET done = 1 WHERE id = ?` |
| D | Delete | `DELETE FROM tasks WHERE id = ?` |

## Danger: never forget WHERE

```sql
DELETE FROM tasks;             -- deletes EVERY task!
DELETE FROM tasks WHERE id = 3 -- deletes one
```

A good habit: run a `SELECT` with the same `WHERE` first, to see which rows you're about to change.

## Commit and rollback

- `connection.commit()` saves your changes.
- `connection.rollback()` undoes everything since the last commit.
- `with connection:` does it for you: it commits if all went well and rolls back if there was an
  error. (It doesn't close the connection.)

## Handy extras

```python
cursor = connection.execute("INSERT ...", (...))
cursor.lastrowid      # the id of the new row
cursor.rowcount       # how many rows were changed or deleted
```

## Common mistakes

- Forgetting `WHERE`, or forgetting `commit()`.
- Changing a row by name when two rows share that name. Use the **id**.

## Your turn

1. In VS Code, open this lesson's folder in the Explorer on the left.
2. Open `lesson.py` and click ▷ to run it. Read the code next to its output, and do the
   **TRY IT** changes.
3. Open `exercises.py`, write your answers, and save the file.
4. Open `check.py` and click ▷ to test your answers. Fix and repeat until everything is ✅.
5. Compare your code with `solutions.py`. A different answer that passes is still right!

**Next:** [07_sql_databases/04_joins](../../07_sql_databases/04_joins/README.md)
