"""Makes a practice library database. The lesson and the checker both use it."""

import sqlite3


def make_database():
    """Return a connection to a new database that lives only in memory."""
    db = sqlite3.connect(":memory:")
    db.execute("PRAGMA foreign_keys = ON")     # check that reader_id is a real reader
    db.executescript("""
        CREATE TABLE readers (
            id INTEGER PRIMARY KEY,
            name TEXT
        );
        CREATE TABLE books (
            id INTEGER PRIMARY KEY,
            title TEXT,
            pages INTEGER,
            reader_id INTEGER REFERENCES readers(id)
        );
        INSERT INTO readers (name) VALUES ('Ana'), ('Ben'), ('Cy');
        INSERT INTO books (title, pages, reader_id) VALUES
            ('Holes', 233, 1),
            ('Wonder', 315, 1),
            ('The Hobbit', 310, 2),
            ('Hatchet', 195, NULL);
    """)
    return db
