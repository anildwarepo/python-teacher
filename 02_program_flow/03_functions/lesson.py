"""LESSON 2.3: Functions"""


# --- Defining and calling ---
def total_points(two_pointers, three_pointers):
    """Return the points a basketball player scored."""
    return two_pointers * 2 + three_pointers * 3


print(total_points(4, 2))    # 14
print(total_points(0, 5))    # 15


# --- return vs print ---
def double_and_print(number):
    print(number * 2)


def double(number):
    return number * 2


answer = double_and_print(5)      # shows 10...
print("But answer is", answer)    # ...but gives back None

answer = double(5)
print("Now answer is", answer)
print(double(double(5)))          # returned values can be used again


# --- Default values and named arguments ---
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"


print(greet("Zoe"))
print(greet("Zoe", greeting="Hola"))


# --- Returning more than one value ---
def split_minutes(total):
    return total // 60, total % 60


hours, minutes = split_minutes(135)
print(hours, "hours and", minutes, "minutes")


# --- Functions can use other functions ---
def average(a, b, c):
    return (a + b + c) / 3


def report(name, a, b, c):
    return f"{name}: {average(a, b, c):.1f}"


print(report("Kim", 80, 90, 85))


# --- Scope: secret only exists inside the function ---
def make_secret():
    secret = "banana"
    return secret


print(make_secret())
# print(secret)     # remove the first # to see a NameError

# TRY IT 1: in total_points(4, 2), change the 2 to a 5. Predict the answer!
# TRY IT 2: write a function free_throws(n) that returns n points.
# TRY IT 3: remove the word return from double. What happens, and why?
