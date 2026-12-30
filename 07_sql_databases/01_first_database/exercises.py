"""EXERCISES: write your answers in this file, save it, then run check.py.

Stuck? Re-read README.md, then look at the examples in lesson.py.
"""

# connection is an open database. Use connection.execute("SQL here", (values,))


# Exercise 1: Create a table called pets with these columns:
#   id INTEGER PRIMARY KEY, name TEXT, animal TEXT
def create_table(connection):
    pass


# Exercise 2: Add one pet to the pets table. Use ? marks, and commit.
def add_pet(connection, name, animal):
    pass


# Exercise 3: Return all the names, as a list of strings (not tuples!).
def pet_names(connection):
    pass


# Exercise 4: Return the animal for the pet with this name.
# Return None if there is no such pet.
def find_animal(connection, name):
    pass


# Exercise 5 (challenge): Add many pets in one go.
# pets is a list of tuples like [("Rex", "dog"), ("Tom", "cat")]
def add_pets(connection, pets):
    pass
