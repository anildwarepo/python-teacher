"""SOLUTIONS: try every exercise yourself before you read this file!"""

# Exercise 1
over_20 = "SELECT title, price FROM games WHERE price > 20"

# Exercise 2: single quotes inside, because the Python string uses double quotes.
puzzle_games = "SELECT title FROM games WHERE genre = 'puzzle'"

# Exercise 3: sort first, then keep only 3.
top_3 = "SELECT title, rating FROM games ORDER BY rating DESC LIMIT 3"

# Exercise 4
average_rating = "SELECT AVG(rating) FROM games"

# Exercise 5: GROUP BY comes before ORDER BY.
genre_counts = "SELECT genre, COUNT(*) FROM games GROUP BY genre ORDER BY genre"
