# Project 2: Library system

Build a library where people can borrow and return books and audiobooks. The library is saved
in a JSON file, so nothing is lost when the program ends.

```
1. Show all  2. Add book  3. Add audiobook  4. Borrow  5. Return  6. Quit
Choose: 4
Title: Holes
Your name: Maya
Maya borrowed Holes.
```

## The classes

- `Book` has a `title`, an `author` and a `borrower` (`None` when it's on the shelf).
  It has the methods `borrow(name)` and `give_back()`.
- `Audiobook` **is a** `Book` that also has `minutes`.
- `Library` **has** a list of books. It can `add`, `find`, `save` and `load`.

## Rules

- Borrowing a book that is already out raises a `ValueError`. So does returning one that's on the shelf.
- `find` ignores capitals: `holes` finds `Holes`.
- The menu catches the errors and shows a friendly message.

## You're finished when

- [ ] you can add, borrow and return books
- [ ] borrowing the same book twice shows a message, not a crash
- [ ] everything is still there after you quit and start again
- [ ] an audiobook is still an audiobook after loading

## Make it yours

- Search by author
- Limit each person to 3 books
- Record the date when a book was borrowed, and list the late ones
- Move the data from JSON into a SQL database
