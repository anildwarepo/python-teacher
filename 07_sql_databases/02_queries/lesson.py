"""LESSON 7.2: Asking questions with SELECT"""

from games_data import make_database


def show(connection, question, sql, values=()):
    """Run a query and print the question, the SQL and the rows."""
    print(f"\n{question}\n  {sql}")
    for row in connection.execute(sql, values):
        print("   ", row)


def main():
    db = make_database()

    show(db, "Everything:", "SELECT * FROM games")
    show(db, "Cheap games:", "SELECT title, price FROM games WHERE price < 20")
    show(db, "Good AND cheap:", "SELECT title FROM games WHERE rating >= 4 AND price < 20")
    show(db, "Starts with M:", "SELECT title FROM games WHERE title LIKE 'M%'")
    show(db, "Best first:", "SELECT title, rating FROM games ORDER BY rating DESC")
    show(db, "Top 2:", "SELECT title, rating FROM games ORDER BY rating DESC LIMIT 2")
    show(db, "How many?", "SELECT COUNT(*) FROM games")
    show(db, "Average price:", "SELECT ROUND(AVG(price), 2) FROM games")
    show(db, "By genre:", "SELECT genre, COUNT(*), AVG(price) FROM games GROUP BY genre")
    show(
        db,
        "Genres where the average rating is above 4:",
        "SELECT genre, AVG(rating) FROM games GROUP BY genre HAVING AVG(rating) > 4",
    )

    # --- Values that come from Python still use ? ---
    budget = 25
    show(db, f"Under {budget}:", "SELECT title FROM games WHERE price <= ?", (budget,))

    # --- A query that gives one number ---
    most_expensive = db.execute("SELECT MAX(price) FROM games").fetchone()[0]
    print("\nMost expensive:", most_expensive)

    db.close()


if __name__ == "__main__":
    main()

# TRY IT 1: show the action games, from cheapest to most expensive.
# TRY IT 2: find the cheapest price in each genre.
# TRY IT 3: write WHERE after ORDER BY and read the error.
