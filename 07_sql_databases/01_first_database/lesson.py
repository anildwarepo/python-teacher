"""LESSON 7.1: Your first database"""

import sqlite3
from pathlib import Path

DATABASE = Path(__file__).parent / "school.db"


def main():
    connection = sqlite3.connect(DATABASE)

    # --- Start fresh each time, so the lesson always gives the same result ---
    connection.execute("DROP TABLE IF EXISTS students")

    # --- Make a table ---
    connection.execute("""
        CREATE TABLE students (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            age INTEGER
        )
    """)

    # --- Add one row. The ? marks are filled in from the tuple. ---
    connection.execute("INSERT INTO students (name, age) VALUES (?, ?)", ("Ana", 13))

    # --- Add many rows ---
    more = [("Ben", 14), ("Cy", 13), ("Dee", 15)]
    connection.executemany("INSERT INTO students (name, age) VALUES (?, ?)", more)

    connection.commit()            # save!

    # --- Read everything: * means "all columns" ---
    rows = connection.execute("SELECT * FROM students").fetchall()
    print(rows)

    # --- Loop over the rows and unpack each tuple ---
    for name, age in connection.execute("SELECT name, age FROM students"):
        print(f"{name} is {age}")

    # --- fetchone gives one row, or None ---
    row = connection.execute("SELECT age FROM students WHERE name = ?", ("Ben",)).fetchone()
    print("Ben's row:", row, "so the age is", row[0])

    # --- Why ? is important ---
    nasty = "x' OR 'a' = 'a"       # someone types this instead of a name
    unsafe = f"SELECT name FROM students WHERE name = '{nasty}'"
    print("Unsafe f-string leaks:", connection.execute(unsafe).fetchall())
    safe = "SELECT name FROM students WHERE name = ?"
    print("Safe ? finds:", connection.execute(safe, (nasty,)).fetchall())

    connection.close()


if __name__ == "__main__":
    main()

# TRY IT 1: add yourself to the list called more.
# TRY IT 2: add a column called city to the table (you must change the INSERTs too).
# TRY IT 3: write a second program that opens school.db and only reads it.
#           The data is still there!
