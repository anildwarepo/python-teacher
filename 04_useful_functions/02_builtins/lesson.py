"""LESSON 4.2: Built-in functions"""

scores = [88, 92, 79, 95]
names = ["Ana", "Ben", "Cy", "Dee"]

# --- Measuring ---
print(len(scores), sum(scores), min(scores), max(scores))
print(abs(-5), round(2.567, 1))
print(max([], default=0))

# --- Function or method? ---
print(len("banana"))             # a function: the value goes inside the brackets
print("banana".count("a"))       # a method: it comes after the value and a dot

# --- enumerate: position and item ---
for place, name in enumerate(names, start=1):
    print(f"{place}. {name}")

# --- zip: walk through two lists together ---
for name, score in zip(names, scores):
    print(f"{name} scored {score}")

grades = dict(zip(names, scores))
print(grades)

# --- any and all ---
passed = [score >= 80 for score in scores]     # you'll learn this in lesson 4.3
print(passed)
print("Did anyone pass?", any(passed))
print("Did everyone pass?", all(passed))

# --- reversed ---
for name in reversed(names):
    print(name, end=" ")
print()

# --- Why you shouldn't reuse built-in names ---
sum = 5                      # now sum is a number, not a function!
try:
    print(sum([1, 2, 3]))
except TypeError as error:
    print("Oops:", error)
del sum                      # delete our variable and the real sum is back
print(sum([1, 2, 3]))

# TRY IT 1: start the numbering at 100.
# TRY IT 2: remove one score from scores. What does zip do?
# TRY IT 3: run help(sorted) in the Python prompt.
