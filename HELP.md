# Help! I'm stuck

## The unstuck checklist

1. **Read the last line of the error.** Then go to the line number it gives you.
2. **Say your code out loud**, line by line. What does each line really do?
3. **Print things.** Add `print("total is", total)` to see what a variable holds.
4. **Make it smaller.** Get one tiny part working before adding the next.
5. **Look back** at the lesson's `README.md` and `lesson.py`.
6. **Take a break.** Ten minutes away fixes more bugs than you'd think.
7. **Peek at one solution**, close it, then write the code from memory.

You can also ask Python itself. In the terminal type `python3`, then:

```python
help(str.upper)     # how does this work?   (press q to leave)
dir([])             # what can a list do?
type("hello")       # what kind of thing is this?
exit()              # leave Python
```

The official tutorial is at [docs.python.org/3/tutorial](https://docs.python.org/3/tutorial/).

## What the errors mean

| Error | What it usually means | Check for |
|---|---|---|
| `SyntaxError` | Python can't read the line | Missing `:`, quote or bracket, here or on the line above |
| `IndentationError` | The spaces at the start are wrong | Use 4 spaces inside `if`, `for`, `def` |
| `NameError` | Python doesn't know that name | Spelling, capitals, missing quotes, using it before creating it |
| `TypeError` | Wrong kind of data | Mixing text and numbers, wrong number of arguments |
| `ValueError` | Right kind, bad value | `int("hello")` |
| `IndexError` | That position doesn't exist | A list of 3 items has positions 0, 1, 2 |
| `KeyError` | That key isn't in the dictionary | Spelling, or use `.get()` |
| `AttributeError` | That thing can't do that | Spelling after the dot, or the variable is `None` |
| `ZeroDivisionError` | You divided by zero | An empty list when finding an average |
| `FileNotFoundError` | No file at that path | File name, and which folder you are in |
| `ModuleNotFoundError` | That module isn't installed | Spelling, or Module 8 setup |

**No error but the wrong answer?** That's a *logic bug*. Print your variables at each
step and find the first place where a value isn't what you expected.

**Program never stops?** Press `Ctrl` + `C`. A `while` loop's condition probably never becomes false.

## Glossary

- **Argument**: a value you give to a function when you call it.
- **Attribute**: a variable that belongs to an object, like `dog.name`.
- **Boolean**: `True` or `False`.
- **Bytecode**: the simple steps that Python translates your code into.
- **Call**: to run a function, using brackets: `greet()`.
- **Class**: a blueprint for making objects.
- **Database**: organised data that is stored so you can search it quickly.
- **Data frame**: a table in Python, with rows and named columns.
- **Dictionary**: pairs of keys and values.
- **Enum**: a class for a fixed set of choices.
- **Function**: a named block of code you can reuse.
- **Immutable**: can't be changed after it is made.
- **Index**: the position of an item. Counting starts at 0.
- **Interpreter**: the program (`python3`) that reads and runs your code.
- **Iterate**: to go through items one at a time.
- **JSON**: a text format for saving and sharing data.
- **Loop**: code that repeats.
- **Method**: a function that belongs to an object, like `name.upper()`.
- **Module**: a file of Python code you can `import`.
- **Mutable**: can be changed after it is made (lists can, strings and tuples can't).
- **Object**: a thing made from a class.
- **Parameter**: the name for a function's input, in the `def` line.
- **Property**: a method you read like an attribute, without brackets.
- **Return**: to send an answer back from a function.
- **SQL**: the language used to talk to databases.
- **String**: text, inside quotes.
- **Variable**: a name for a value.
