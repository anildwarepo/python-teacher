"""LESSON 6.2: CSV files"""

import csv
from pathlib import Path

FOLDER = Path(__file__).parent
OUTPUT = FOLDER / "output"
OUTPUT.mkdir(exist_ok=True)


def load_students():
    """Return the CSV file as a list of dictionaries, with real numbers."""
    students = []
    with open(FOLDER / "students.csv", newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            row["age"] = int(row["age"])           # text -> number
            row["points"] = int(row["points"])
            students.append(row)
    return students


def main():
    students = load_students()
    print(students[0])
    print("Tricky name:", students[4]["name"])     # the comma is safe

    # --- It's a list of dictionaries, so you already know what to do! ---
    soccer = [s["name"] for s in students if s["sport"] == "soccer"]
    print("Soccer players:", soccer)
    average = sum(s["points"] for s in students) / len(students)
    print("Average points:", average)

    # --- Writing a new CSV with the top students ---
    ranked = sorted(students, key=lambda s: s["points"], reverse=True)
    path = OUTPUT / "top.csv"
    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["name", "points"], extrasaction="ignore")
        writer.writeheader()
        writer.writerows(ranked[:3])               # extra columns are ignored
    print(path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()

# TRY IT 1: open students.csv in a spreadsheet program.
# TRY IT 2: add a student, then run this again.
# TRY IT 3: print the average age.
