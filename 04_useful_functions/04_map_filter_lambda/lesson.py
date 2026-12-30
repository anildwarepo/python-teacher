"""LESSON 4.4: lambda, map and filter"""


# --- Functions are values ---
def shout(text):
    return text.upper() + "!"


my_function = shout            # no brackets: we store the function itself
print(my_function("hello"))


def apply_twice(function, value):
    return function(function(value))


print(apply_twice(shout, "wow"))

# --- lambda: a tiny function ---
print(apply_twice(lambda n: n * 10, 5))

# --- map: change every item ---
typed = ["10", "20", "30"]
numbers = list(map(int, typed))
print(numbers, sum(numbers))
print(list(map(lambda n: n / 10, numbers)))

# --- filter: keep some items ---
print(list(filter(lambda n: n > 15, numbers)))

# --- The same with comprehensions ---
print([int(text) for text in typed])
print([n for n in numbers if n > 15])

# --- A dictionary of functions: a neat trick for menus ---
actions = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "*": lambda a, b: a * b,
}
print(actions["*"](6, 7))

# TRY IT 1: add "/" to actions and use it.
# TRY IT 2: use map to make every word in a list upper case: map(str.upper, words)
# TRY IT 3: print a map without list(). What do you see?
