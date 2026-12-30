"""Module 7 practice 1: Music library"""

import sqlite3

SONGS = [
    ("Blue Sky", "Nova", 215), ("Night Drive", "Nova", 212),
    ("Paper Boats", "The Kites", 187), ("Windmill", "The Kites", 240),
    ("Gravity", "Orbit", 199), ("Moonwalk", "Orbit", 305),
]


def make_database():
    db = sqlite3.connect(":memory:")       # use a file name instead to keep the data
    db.execute("""
        CREATE TABLE songs (
            id INTEGER PRIMARY KEY,
            title TEXT,
            artist TEXT,
            seconds INTEGER,
            plays INTEGER DEFAULT 0
        )
    """)
    with db:
        db.executemany("INSERT INTO songs (title, artist, seconds) VALUES (?, ?, ?)", SONGS)
    return db


def play(db, title):
    with db:
        cursor = db.execute("UPDATE songs SET plays = plays + 1 WHERE title = ?", (title,))
    if cursor.rowcount == 0:               # nothing was changed, so no such song
        print(f"I can't find {title}.")
    else:
        print(f"Playing {title}...")


def main():
    db = make_database()
    for title in ["Night Drive", "Blue Sky", "Night Drive", "Night Drive", "Unknown Song"]:
        play(db, title)

    print("Top songs:")
    top = db.execute("SELECT title, artist, plays FROM songs ORDER BY plays DESC, title LIMIT 3")
    for title, artist, plays in top:
        print(f"  {title} by {artist} ({plays} plays)")

    print("Artists:")
    artists = db.execute("SELECT artist, COUNT(*), SUM(seconds) FROM songs GROUP BY artist")
    for artist, count, seconds in artists:
        print(f"  {artist}: {count} songs, {seconds / 60:.1f} minutes")
    db.close()


if __name__ == "__main__":
    main()
