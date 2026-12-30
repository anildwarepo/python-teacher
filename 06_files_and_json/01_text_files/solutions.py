"""SOLUTIONS: try every exercise yourself before you read this file!"""

# Exercise 1: "w" replaces the old contents.
def save_text(path, text):
    with open(path, "w", encoding="utf-8") as file:
        file.write(text)


# Exercise 2: rstrip("\n") removes only the new line. strip() is fine too.
def read_lines(path):
    with open(path, encoding="utf-8") as file:
        return [line.rstrip("\n") for line in file]


# Exercise 3: "a" keeps what is there.
def add_line(path, line):
    with open(path, "a", encoding="utf-8") as file:
        file.write(line + "\n")


# Exercise 4: int() ignores the \n, so we don't need strip here.
def sum_file(path):
    total = 0
    with open(path, encoding="utf-8") as file:
        for line in file:
            total += int(line)
    return total


# Exercise 5: split() with nothing inside splits on spaces AND new lines.
def count_words(path):
    try:
        with open(path, encoding="utf-8") as file:
            return len(file.read().split())
    except FileNotFoundError:
        return 0
