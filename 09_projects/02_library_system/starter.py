"""PROJECT 2: Library system (starter)

Fill in the TODOs in order. Run the program after each one.
"""

import json
from pathlib import Path

DATA_FILE = Path(__file__).parent / "my_library.json"


class Book:
    def __init__(self, title, author, borrower=None):
        self.title = title
        self.author = author
        self.borrower = borrower

    def borrow(self, name):
        """Lend the book to name. Raise a ValueError if it's already out."""
        # TODO 1

    def give_back(self):
        """Put the book back on the shelf. Raise a ValueError if it wasn't out."""
        # TODO 2

    def __str__(self):
        # TODO 3: "Holes by Louis Sachar [on the shelf]"
        #     or  "Holes by Louis Sachar [borrowed by Maya]"
        return self.title

    def to_dict(self):
        """Return a dictionary that JSON can save."""
        return {
            "type": "book",
            "title": self.title,
            "author": self.author,
            "borrower": self.borrower,
        }


# TODO 4: write class Audiobook(Book). It also has minutes.
#         Override __str__ and to_dict (use "type": "audiobook").


class Library:
    def __init__(self):
        self.books = []

    def add(self, book):
        # TODO 5
        pass

    def find(self, title):
        """Return the book with this title, or raise a ValueError."""
        # TODO 6: ignore capitals by using .lower()

    def save(self, path):
        """Save every book to a JSON file."""
        # TODO 7: make a list of book.to_dict() and use json.dump

    def load(self, path):
        """Load the books from a JSON file. Do nothing if there is no file."""
        # TODO 8: check "type" to decide between Book and Audiobook


def main():
    library = Library()
    library.load(DATA_FILE)
    while True:
        print("\n1. Show all  2. Add book  3. Add audiobook  4. Borrow  5. Return  6. Quit")
        choice = input("Choose: ")
        if choice == "1":
            for book in library.books:
                print(" ", book)
        elif choice == "6":
            library.save(DATA_FILE)
            print("Saved. Goodbye!")
            break
        # TODO 9: choices 2 to 5. Catch ValueError and print the message.
        else:
            print("Please choose from 1 to 6.")


if __name__ == "__main__":
    main()
