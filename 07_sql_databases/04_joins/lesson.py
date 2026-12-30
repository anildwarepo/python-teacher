"""LESSON 7.4: Joining tables"""

import sqlite3

from library_data import make_database


def show(title, rows):
    print(f"\n{title}")
    for row in rows:
        print("  ", row)


def main():
    db = make_database()
    show("readers:", db.execute("SELECT * FROM readers"))
    show("books (the last number is reader_id):", db.execute("SELECT * FROM books"))

    show("JOIN: who has which book?", db.execute("""
        SELECT readers.name, books.title
        FROM books
        JOIN readers ON books.reader_id = readers.id
    """))

    show("LEFT JOIN: every reader, even with no books", db.execute("""
        SELECT readers.name, books.title
        FROM readers
        LEFT JOIN books ON books.reader_id = readers.id
    """))

    show("Books and pages for each reader", db.execute("""
        SELECT readers.name, COUNT(books.id), COALESCE(SUM(books.pages), 0)
        FROM readers
        LEFT JOIN books ON books.reader_id = readers.id
        GROUP BY readers.id
    """))       # COALESCE(x, 0) means: use 0 if x is NULL

    show("Books on the shelf (nobody has them)", db.execute("""
        SELECT title FROM books WHERE reader_id IS NULL
    """))       # NULL needs IS, not =

    # --- The database protects the link between the tables ---
    try:
        db.execute("INSERT INTO books (title, reader_id) VALUES ('Ghost', 99)")
    except sqlite3.IntegrityError as error:
        print("\nRefused, there is no reader 99:", error)

    db.close()


if __name__ == "__main__":
    main()

# TRY IT 1: add a new reader and a book for them in library_data.py, at the
#           END of each list. (check.py uses that file, so undo it afterwards!)
# TRY IT 2: show only the books that Ana has.
# TRY IT 3: remove the ON line from the first JOIN. How many rows do you get?
