"""SOLUTIONS: try every exercise yourself before you read this file!"""

# Exercise 1: ON links the two tables.
borrowed = """
    SELECT books.title, readers.name
    FROM books
    JOIN readers ON books.reader_id = readers.id
"""

# Exercise 2: join first, then filter with WHERE.
ana_books = """
    SELECT books.title
    FROM books
    JOIN readers ON books.reader_id = readers.id
    WHERE readers.name = 'Ana'
"""

# Exercise 3: readers must come first, because LEFT JOIN keeps the first table.
everyone = """
    SELECT readers.name, books.title
    FROM readers
    LEFT JOIN books ON books.reader_id = readers.id
"""

# Exercise 4: COUNT(books.id) skips NULL, so Cy gets 0. COUNT(*) would give 1.
book_counts = """
    SELECT readers.name, COUNT(books.id)
    FROM readers
    LEFT JOIN books ON books.reader_id = readers.id
    GROUP BY readers.id
    ORDER BY COUNT(books.id) DESC
"""
