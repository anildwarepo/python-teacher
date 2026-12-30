"""LESSON 3.4: Sets"""

# --- No duplicates ---
colors = {"red", "blue", "red"}
print(sorted(colors))            # sorted, because sets have no fixed order

colors.add("green")
colors.add("red")                # already there, so nothing happens
colors.discard("blue")           # remove it, if it is there
print(sorted(colors))
print("green" in colors)

# --- Removing duplicates from a list ---
visitors = ["Ana", "Ben", "Ana", "Cy", "Ben"]
unique = set(visitors)
print(f"{len(visitors)} visits by {len(unique)} different people")

# --- Comparing groups ---
soccer = {"Ana", "Ben", "Cy"}
chess = {"Cy", "Dee"}
print("Both:       ", sorted(soccer & chess))
print("Either:     ", sorted(soccer | chess))
print("Only soccer:", sorted(soccer - chess))
print("Just one:   ", sorted(soccer ^ chess))

# --- Empty set ---
print(type({}), type(set()))

# --- A real use: which letters haven't been used? ---
alphabet = set("abcdefghijklmnopqrstuvwxyz")
used = set("the quick brown fox")
print("Unused letters:", sorted(alphabet - used))

# TRY IT 1: make sets of two friends' favourite foods and find what they share.
# TRY IT 2: how many different letters are in "mississippi"?
# TRY IT 3: print colors[0] and read the error.
