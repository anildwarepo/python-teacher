"""LESSON 3.3: Dictionaries"""

player = {"name": "Ana", "level": 5}
print(player)
print(player["name"])

# --- Adding, changing, removing ---
player["coins"] = 100
player["level"] += 1
print(player)
del player["coins"]
print(player)

# --- Missing keys ---
print(player.get("age"))          # None, instead of a crash
print(player.get("age", 0))       # our own default
if "level" in player:
    print("We know the level")

# --- Looping ---
prices = {"pizza": 8, "juice": 3, "cake": 5}
for food, price in prices.items():
    print(f"{food} costs {price}")
print("Total:", sum(prices.values()))

# --- Counting things ---
counts = {}
for letter in "banana":
    counts[letter] = counts.get(letter, 0) + 1
print(counts)

# --- Grouping things ---
students = [("Ana", "red"), ("Ben", "blue"), ("Cy", "red")]
teams = {}
for name, team in students:
    if team not in teams:
        teams[team] = []          # first time we see this team
    teams[team].append(name)
print(teams)

# TRY IT 1: add two foods to prices.
# TRY IT 2: count the letters in your full name.
# TRY IT 3: print player["age"] and read the error.
