"""LESSON 7.3: Changing data"""

import sqlite3


def create_table(db):
    # SQLite has no True/False type, so we store 0 for not done and 1 for done.
    db.execute("CREATE TABLE tasks (id INTEGER PRIMARY KEY, title TEXT, done INTEGER DEFAULT 0)")


def add_task(db, title):
    with db:                                   # commits for us
        cursor = db.execute("INSERT INTO tasks (title) VALUES (?)", (title,))
    return cursor.lastrowid


def finish_task(db, task_id):
    with db:
        cursor = db.execute("UPDATE tasks SET done = 1 WHERE id = ?", (task_id,))
    return cursor.rowcount == 1                # True if a task was found


def delete_task(db, task_id):
    with db:
        db.execute("DELETE FROM tasks WHERE id = ?", (task_id,))


def show_tasks(db):
    for task_id, title, done in db.execute("SELECT id, title, done FROM tasks"):
        box = "[x]" if done else "[ ]"
        print(f"  {box} {task_id}. {title}")


def main():
    db = sqlite3.connect(":memory:")
    create_table(db)

    homework = add_task(db, "Do maths homework")
    dog = add_task(db, "Walk the dog")
    add_task(db, "Practise Python")
    print("After adding:")
    show_tasks(db)

    finish_task(db, homework)
    delete_task(db, dog)
    print("After finishing one and deleting one:")
    show_tasks(db)
    print("Finishing task 99 worked?", finish_task(db, 99))

    # --- Rollback: undo changes that aren't saved yet ---
    db.execute("DELETE FROM tasks")            # oops, no WHERE!
    print("Tasks left:", db.execute("SELECT COUNT(*) FROM tasks").fetchone()[0])
    db.rollback()
    print("After rollback:", db.execute("SELECT COUNT(*) FROM tasks").fetchone()[0])

    db.close()


if __name__ == "__main__":
    main()

# TRY IT 1: write rename_task(db, task_id, new_title).
# TRY IT 2: show only the tasks that aren't done.
# TRY IT 3: use a file instead of ":memory:" so that your tasks are kept.
