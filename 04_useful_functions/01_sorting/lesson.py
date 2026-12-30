"""LESSON 4.1: Sorting"""

numbers = [30, 4, 21]

# --- sorted makes a new list ---
print(sorted(numbers))
print(sorted(numbers, reverse=True))
print("Unchanged:", numbers)

# --- .sort() changes the list itself ---
numbers.sort()
print("Changed:", numbers)

# --- Sorting text ---
words = ["banana", "Apple", "fig"]
print(sorted(words))                    # capitals come first
print(sorted(words, key=str.lower))     # ignore capitals
print(sorted(words, key=len))           # by length

# --- Sorting dictionaries ---
players = [
    {"name": "Ana", "goals": 12},
    {"name": "Ben", "goals": 15},
    {"name": "Cy", "goals": 12},
]


def get_goals(player):
    return player["goals"]


for player in sorted(players, key=get_goals, reverse=True):
    print(player["name"], player["goals"])

# --- The same thing with a lambda ---
ranking = sorted(players, key=lambda player: player["goals"], reverse=True)
print("Winner:", ranking[0]["name"])

# --- Sort by two things: most goals first, then by name ---
ranking = sorted(players, key=lambda player: (-player["goals"], player["name"]))
print([player["name"] for player in ranking])

# --- max and min understand key too ---
print(max(words, key=len))

# TRY IT 1: sort players by name.
# TRY IT 2: sort words by their last letter: key=lambda word: word[-1]
# TRY IT 3: print sorted(["10", "9", "100"]). Fix it with key=int.
