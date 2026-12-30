"""LESSON 6.1: Text files"""

from pathlib import Path

FOLDER = Path(__file__).parent       # the folder this program is in
OUTPUT = FOLDER / "output"
OUTPUT.mkdir(exist_ok=True)          # make the folder if it isn't there yet

diary = OUTPUT / "diary.txt"

# --- Writing (erases anything that was there) ---
with open(diary, "w", encoding="utf-8") as file:
    file.write("Monday: learned about files\n")
    file.write("Tuesday: ate pizza\n")

# --- Appending (adds to the end) ---
with open(diary, "a", encoding="utf-8") as file:
    file.write("Wednesday: wrote a program\n")

# --- Reading everything at once ---
with open(diary, encoding="utf-8") as file:
    print(file.read())

# --- Reading line by line ---
with open(diary, encoding="utf-8") as file:
    for number, line in enumerate(file, start=1):
        print(number, line.strip())

# --- Turning text into data ---
total = 0
with open(FOLDER / "scores.txt", encoding="utf-8") as file:
    for line in file:
        name, score = line.strip().split(",")
        print(f"{name} got {score}")
        total += int(score)          # it's text until we convert it
print("Total:", total)

# --- Files that might not exist ---
try:
    with open(FOLDER / "treasure.txt", encoding="utf-8") as file:
        print(file.read())
except FileNotFoundError:
    print("No treasure here!")

print("Does the diary exist?", diary.exists())

# TRY IT 1: open output/diary.txt in VS Code and look at it.
# TRY IT 2: change the "a" to "w". What happens to Monday and Tuesday?
# TRY IT 3: add your own line to scores.txt and run this again.
