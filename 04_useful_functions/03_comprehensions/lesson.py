"""LESSON 4.3: Comprehensions"""

numbers = [1, 2, 3, 4, 5, 6]

# --- The long way ---
squares = []
for n in numbers:
    squares.append(n * n)
print(squares)

# --- The short way ---
print([n * n for n in numbers])

# --- With a filter ---
print([n for n in numbers if n % 2 == 0])

# --- Change and filter at once ---
names = ["ana", "ben", "christopher"]
print([name.title() for name in names if len(name) < 5])

# --- Choosing between two values ---
print(["even" if n % 2 == 0 else "odd" for n in numbers])

# --- Dictionary and set versions ---
print({name: len(name) for name in names})
print(sorted({name[0] for name in names}))

# --- With sum: how many passed? ---
scores = [45, 88, 92, 30]
print("Passed:", sum(1 for score in scores if score >= 50))

# --- With a list of dictionaries ---
players = [{"name": "Ana", "goals": 12}, {"name": "Ben", "goals": 3}]
print([player["name"] for player in players if player["goals"] > 5])

# TRY IT 1: make a list of the cubes (n ** 3) of 1 to 10.
# TRY IT 2: change the filter to keep names LONGER than 5 letters.
# TRY IT 3: rewrite one of these as a normal loop.
