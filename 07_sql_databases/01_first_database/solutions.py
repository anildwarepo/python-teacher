"""SOLUTIONS: try every exercise yourself before you read this file!"""

# Exercise 1: triple quotes let the SQL use several lines.
def create_table(connection):
    connection.execute("""
        CREATE TABLE pets (
            id INTEGER PRIMARY KEY,
            name TEXT,
            animal TEXT
        )
    """)


# Exercise 2: we leave out id, and SQLite fills it in.
def add_pet(connection, name, animal):
    connection.execute("INSERT INTO pets (name, animal) VALUES (?, ?)", (name, animal))
    connection.commit()


# Exercise 3: every row is a tuple, even with one column, so take row[0].
def pet_names(connection):
    rows = connection.execute("SELECT name FROM pets").fetchall()
    return [row[0] for row in rows]


# Exercise 4: (name,) needs the comma to be a tuple.
def find_animal(connection, name):
    row = connection.execute("SELECT animal FROM pets WHERE name = ?", (name,)).fetchone()
    if row is None:
        return None
    return row[0]


# Exercise 5
def add_pets(connection, pets):
    connection.executemany("INSERT INTO pets (name, animal) VALUES (?, ?)", pets)
    connection.commit()
