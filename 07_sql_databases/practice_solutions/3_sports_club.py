"""Module 7 practice 3: Sports club"""

import sqlite3


def make_database():
    db = sqlite3.connect(":memory:")
    db.execute("PRAGMA foreign_keys = ON")        # check the links between the tables
    db.execute("CREATE TABLE teams (id INTEGER PRIMARY KEY, name TEXT UNIQUE)")
    db.execute("""
        CREATE TABLE players (
            id INTEGER PRIMARY KEY,
            name TEXT,
            team_id INTEGER REFERENCES teams(id)
        )
    """)
    with db:
        db.executemany("INSERT INTO teams (name) VALUES (?)", [("Hawks",), ("Sharks",), ("Wolves",)])
        db.executemany(
            "INSERT INTO players (name, team_id) VALUES (?, ?)",
            [("Ana", 1), ("Ben", 1), ("Cy", 2)],
        )
    return db


def show_players(db):
    rows = db.execute("""
        SELECT players.name, teams.name
        FROM players
        JOIN teams ON players.team_id = teams.id
        ORDER BY players.name
    """)
    for player, team in rows:
        print(f"{player} plays for {team}")


def show_sizes(db):
    # COUNT(players.id) skips NULL, so an empty team gets 0.
    rows = db.execute("""
        SELECT teams.name, COUNT(players.id)
        FROM teams
        LEFT JOIN players ON players.team_id = teams.id
        GROUP BY teams.id
        ORDER BY teams.name
    """)
    for team, size in rows:
        print(f"{team}: {size} players")


def move_player(db, player, team):
    row = db.execute("SELECT id FROM teams WHERE name = ?", (team,)).fetchone()
    if row is None:
        print(f"There is no team called {team}.")
        return
    with db:
        db.execute("UPDATE players SET team_id = ? WHERE name = ?", (row[0], player))
    print(f"Moved {player} to {team}")


def main():
    db = make_database()
    show_players(db)
    show_sizes(db)
    move_player(db, "Ben", "Wolves")
    show_sizes(db)
    try:
        with db:
            db.execute("INSERT INTO players (name, team_id) VALUES (?, ?)", ("Dee", 99))
    except sqlite3.IntegrityError:
        print("Refused: that team doesn't exist.")
    db.close()


if __name__ == "__main__":
    main()
