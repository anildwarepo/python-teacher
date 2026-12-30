"""LESSON 3.2: Tuples"""

# --- Making and reading ---
point = (3, 7)
print(point, point[0], len(point))

# --- Unpacking ---
x, y = point
print(f"x={x}, y={y}")

# --- They can't be changed ---
try:
    point[0] = 99
except TypeError as error:
    print("Not allowed:", error)

# --- A list of tuples is a simple table ---
players = [("Ana", 12), ("Ben", 9), ("Cy", 15)]
for name, goals in players:
    print(f"{name:5} {goals:3}")       # :5 and :3 line up the columns


# --- Returning several values ---
def smallest_and_biggest(numbers):
    return min(numbers), max(numbers)


low, high = smallest_and_biggest([4, 9, 1, 7])
print(low, high)

# --- Changing between list and tuple ---
print(list(point))
print(tuple([1, 2, 3]))

# --- The one-item comma ---
print(type((5)), type((5,)))

# TRY IT 1: add a player to the players list.
# TRY IT 2: try  a, b, c = point  and read the error.
# TRY IT 3: make a tuple for your birthday (year, month, day) and unpack it.
