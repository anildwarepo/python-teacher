"""PROJECT 2: Library system (solution)"""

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
        if self.borrower is not None:
            raise ValueError(f"{self.title} is already borrowed by {self.borrower}.")
        self.borrower = name

    def give_back(self):
        """Put the book back on the shelf. Raise a ValueError if it wasn't out."""
        if self.borrower is None:
            raise ValueError(f"{self.title} is already on the shelf.")
        self.borrower = None

    def __str__(self):
        if self.borrower is None:
            status = "on the shelf"
        else:
            status = f"borrowed by {self.borrower}"
        return f"{self.title} by {self.author} [{status}]"

    def to_dict(self):
        """Return a dictionary that JSON can save."""
        return {
            "type": "book",
            "title": self.title,
            "author": self.author,
            "borrower": self.borrower,
        }


class Audiobook(Book):
    def __init__(self, title, author, minutes, borrower=None):
        super().__init__(title, author, borrower)
        self.minutes = minutes

    def __str__(self):
        return f"{super().__str__()} ({self.minutes} min audio)"

    def to_dict(self):
        data = super().to_dict()          # start with everything a Book saves
        data["type"] = "audiobook"
        data["minutes"] = self.minutes
        return data


class Library:
    def __init__(self):
        self.books = []

    def add(self, book):
        self.books.append(book)

    def find(self, title):
        """Return the book with this title, or raise a ValueError."""
        for book in self.books:
            if book.title.lower() == title.strip().lower():
                return book
        raise ValueError(f"We don't have {title}.")

    def save(self, path):
        """Save every book to a JSON file."""
        with open(path, "w", encoding="utf-8") as file:
            json.dump([book.to_dict() for book in self.books], file, indent=2)

    def load(self, path):
        """Load the books from a JSON file. Do nothing if there is no file."""
        try:
            with open(path, encoding="utf-8") as file:
                saved_books = json.load(file)
        except FileNotFoundError:
            return
        for data in saved_books:
            if data["type"] == "audiobook":
                book = Audiobook(data["title"], data["author"], data["minutes"], data["borrower"])
            else:
                book = Book(data["title"], data["author"], data["borrower"])
            self.add(book)


def handle(library, choice):
    """Do what the user chose. This may raise a ValueError."""
    if choice == "1":
        if not library.books:
            print("The library is empty.")
        for book in library.books:
            print(" ", book)            # print uses __str__ (polymorphism!)
    elif choice in ("2", "3"):
        title = input("Title: ").strip()
        author = input("Author: ").strip()
        if choice == "2":
            library.add(Book(title, author))
        else:
            try:
                minutes = int(input("Minutes: "))
            except ValueError:
                raise ValueError("Minutes must be a whole number.")
            library.add(Audiobook(title, author, minutes))
        print(f"Added {title}.")
    elif choice == "4":
        book = library.find(input("Title: "))
        name = input("Your name: ").strip()
        book.borrow(name)
        print(f"{name} borrowed {book.title}.")
    elif choice == "5":
        book = library.find(input("Title: "))
        book.give_back()
        print(f"{book.title} is back on the shelf.")
    else:
        print("Please choose from 1 to 6.")


def main():
    library = Library()
    library.load(DATA_FILE)
    while True:
        print("\n1. Show all  2. Add book  3. Add audiobook  4. Borrow  5. Return  6. Quit")
        choice = input("Choose: ").strip()
        if choice == "6":
            break
        try:
            handle(library, choice)
        except ValueError as error:      # one place deals with every problem
            print(error)
        library.save(DATA_FILE)          # save after every action
    print("Saved. Goodbye!")


if __name__ == "__main__":
    main()
