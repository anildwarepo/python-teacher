"""LESSON 3.1: Lists"""

games = ["Chess", "Mario", "Tetris"]
print(games)
print(games[0], games[-1], len(games))

# --- Changing a list ---
games.append("Zelda")
games[0] = "Checkers"
games.insert(1, "Go")
print(games)

games.remove("Mario")
last = games.pop()
print("Removed", last, "leaving", games)

# --- Looking inside ---
print("Tetris" in games)
print(games.index("Tetris"))      # its position

# --- Counting, joining and reversing ---
rolls = [6, 2, 6]
print("Sixes:", rolls.count(6))
rolls.extend([1, 6])              # adds each item (append would add one list)
print(rolls)
rolls.reverse()                   # changes the list itself
print(rolls)

# --- Looping ---
for game in games:
    print("I like", game)

# --- Working with numbers ---
scores = [88, 92, 79, 95]
print(sum(scores), max(scores), min(scores))
print("Average:", sum(scores) / len(scores))
print(scores[1:3])                # a slice: positions 1 and 2

# --- Building a new list ---
high_scores = []
for score in scores:
    if score > 90:
        high_scores.append(score)
print("High scores:", high_scores)

# --- Watch out: two names, one list ---
a = [1, 2, 3]
b = a              # NOT a copy
b.append(4)
print("a changed too:", a)

c = a.copy()       # a real copy
c.append(5)
print("a is safe:", a, "and c is", c)

# TRY IT 1: make a list of 5 foods and print each one with a loop.
# TRY IT 2: print games[99] and read the error.
# TRY IT 3: change the high score limit to 80.
