"""LESSON 1.3: Strings"""

word = "Python"

# --- Positions and slices ---
print(word[0], word[-1])     # P n
print(word[0:2])             # Py   (stops before position 2)
print(word[2:])              # thon (from position 2 to the end)
print(word[::-1])            # nohtyP
print(len(word))             # 6

# --- Joining and repeating ---
print("rain" + "bow")
print("ha" * 3)

# --- f-strings ---
name = "Ana"
goals = 4
games = 3
print(f"{name} scored {goals} goals in {games} games.")
print(f"That is {goals / games:.2f} per game.")   # :.2f means 2 decimal places

# --- Methods make a new string ---
messy = "   Hello World   "
clean = messy.strip()
print(clean)
print(clean.upper())
print(clean.lower())
print(clean.replace("World", "Python"))
print(clean.count("l"))
print(clean)                 # still "Hello World": the original never changed

# --- Methods can be chained, working left to right ---
print("  sUpEr MaRiO ".strip().title())

# --- Splitting and searching ---
print("red,green,blue".split(","))   # a list (more in Module 3)
print("cat" in "education")          # True

# --- Special characters ---
print("Line one\nLine two")          # \n starts a new line

# TRY IT 1: print the last three letters of word using a slice.
# TRY IT 2: remove the f from an f-string. What gets printed?
# TRY IT 3: print word[10] and read the error.
