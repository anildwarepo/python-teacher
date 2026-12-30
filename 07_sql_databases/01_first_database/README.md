# Lesson 7.1: Your first database

A **database** stores data in **tables**, like spreadsheets with strict rules. **SQL** is
the language for talking to it. SQL is used by almost every bank, game, shop and app.

Python includes **SQLite**, a real database that lives in a single file. There's nothing to install.

```python
import sqlite3

connection = sqlite3.connect("school.db")      # open the file (or create it)
connection.execute("CREATE TABLE students (id INTEGER PRIMARY KEY, name TEXT, age INTEGER)")
connection.execute("INSERT INTO students (name, age) VALUES (?, ?)", ("Ana", 13))
connection.commit()                            # save the changes!
rows = connection.execute("SELECT name, age FROM students").fetchall()
connection.close()
```

`rows` is a **list of tuples**: `[("Ana", 13)]`.

## Words to know

- **Table**: one kind of thing (students). **Row**: one student. **Column**: one fact (age).
- **Primary key**: a unique number for each row. SQLite fills it in for you.
- Column types: `INTEGER`, `REAL` (decimal), `TEXT`.

## The golden rule: use `?`

Never put values into SQL with an f-string. Put `?` in the SQL and give the values in a tuple.
SQLite then treats them safely as **data**, never as commands. Otherwise a person could type SQL
into your program and wreck your database. That attack is called **SQL injection**.

## Common mistakes

- Forgetting `commit()`, so your changes are lost.
- One value still needs a comma: `("Ana",)` is a tuple, but `("Ana")` isn't.
- `table already exists`: use `CREATE TABLE IF NOT EXISTS`.

## Your turn

1. In VS Code, open this lesson's folder in the Explorer on the left.
2. Open `lesson.py` and click ▷ to run it. Read the code next to its output, and do the
   **TRY IT** changes.
3. Open `exercises.py`, write your answers, and save the file.
4. Open `check.py` and click ▷ to test your answers. Fix and repeat until everything is ✅.
5. Compare your code with `solutions.py`. A different answer that passes is still right!

**Next:** [07_sql_databases/02_queries](../../07_sql_databases/02_queries/README.md)
