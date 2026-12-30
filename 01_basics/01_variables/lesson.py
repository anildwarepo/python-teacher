"""LESSON 1.1: Variables"""

# --- Making variables ---
player_name = "Maya"     # text goes inside quotes
score = 10               # numbers do not need quotes
lives = 3

print(player_name)
print(score)
print("Lives:", lives)   # print can show several things, separated by commas

# --- Changing a variable ---
# Python works out the right side first, then stores the result on the left.
score = score + 5
print("Score after a coin:", score)

# += is a shortcut that means the same thing
score += 100
print("Score after a boss:", score)

lives -= 1
print("Lives after a fall:", lives)

# --- Copying a value ---
high_score = score       # high_score gets the value score has right now
score = 0                # changing score later does not change high_score
print("High score:", high_score, "Score:", score)

# --- Several at once ---
x, y = 3, 7
x, y = y, x              # swap them!
print("x is", x, "and y is", y)

# TRY IT 1: change player_name to your own name.
# TRY IT 2: make a variable called coins, give it a value, and print it.
# TRY IT 3: misspell score inside a print. Read the last line of the error,
#           then fix it.
