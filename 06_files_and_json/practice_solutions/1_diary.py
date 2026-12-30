"""Module 6 practice 1: Secret diary"""

from datetime import date
from pathlib import Path

OUTPUT = Path(__file__).parent / "output"
DIARY = OUTPUT / "diary.txt"


def write_entry(text):
    OUTPUT.mkdir(exist_ok=True)
    with open(DIARY, "a", encoding="utf-8") as file:      # "a" keeps the old entries
        file.write(f"{date.today()}: {text}\n")


def read_entries():
    """Return every entry as a list. It's empty if there is no diary yet."""
    try:
        with open(DIARY, encoding="utf-8") as file:
            return [line.strip() for line in file]
    except FileNotFoundError:
        return []


def main():
    while True:
        print("\n1. Write  2. Read  3. Search  4. Quit")
        choice = input("Choose: ").strip()
        if choice == "1":
            write_entry(input("What happened today? "))
        elif choice == "2":
            for number, entry in enumerate(read_entries(), start=1):
                print(f"{number}. {entry}")
        elif choice == "3":
            word = input("Search for? ").lower()
            for entry in read_entries():
                if word in entry.lower():
                    print(entry)
        elif choice == "4":
            break
        else:
            print("Please choose from 1 to 4.")


if __name__ == "__main__":
    main()
