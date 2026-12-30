"""LESSON 2.5: Errors and debugging"""


# --- Catching an error ---
def to_number(text):
    """Return text as an int, or None if it isn't a whole number."""
    try:
        return int(text)
    except ValueError:
        print(f"  '{text}' is not a whole number")
        return None


print(to_number("42"))
print(to_number("ten"))


# --- Catching different errors in different ways ---
def share(total, people):
    try:
        answer = total / people
    except ZeroDivisionError:
        return "Nobody to share with"
    except TypeError:
        return "I need numbers"
    else:
        return answer          # only if there was no error


print(share(10, 4))
print(share(10, 0))
print(share("ten", 2))


# --- Raising your own error ---
def set_volume(level):
    if level < 0 or level > 10:
        raise ValueError(f"volume must be 0 to 10, not {level}")
    return level


try:
    set_volume(99)
except ValueError as error:       # "as error" lets us read the message
    print("Problem:", error)


# --- Debugging with print ---
def average(numbers):
    total = 0
    for number in numbers:
        total += number
        # print(f"{number=} {total=}")   # remove the first # to watch it work
    return total / len(numbers)


print(average([70, 80, 90]))


# --- Asking until the answer is good (a very useful pattern) ---
def ask_number(question):
    while True:
        try:
            return int(input(question))
        except ValueError:
            print("Please type a whole number.")


# TRY IT 1: turn on the debugging print in average.
# TRY IT 2: add  print(ask_number("Pick a number: "))  and type some letters.
# TRY IT 3: call set_volume(-1) outside of a try. What does the error show?
