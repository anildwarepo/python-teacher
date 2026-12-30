"""LESSON 3.7: Mutable and immutable"""

import copy

# --- Immutable: a new value is made, and the label moves ---
x = 5
y = x
x = x + 1
print(x, y)                      # 6 5   y is not affected

word = "cat"
word.upper()                     # makes a new string, which we ignored
print(word)                      # cat

# --- Mutable: two labels on one list ---
a = [1, 2]
b = a
b.append(3)
print(a, b)                      # both show the change

# --- == compares contents, "is" asks if it's the same object ---
c = a.copy()
print(a == c, a is c)            # True False
print(a == b, a is b)            # True True


# --- Functions and mutable values ---
def add_bonus_changing(scores):
    scores.append(100)           # changes the caller's list


def add_bonus_safely(scores):
    return scores + [100]        # makes a new list


my_scores = [70, 80]
print(add_bonus_safely(my_scores), "original:", my_scores)
add_bonus_changing(my_scores)
print("original now:", my_scores)


# --- The mutable default trap ---
def bad_add(item, items=[]):
    items.append(item)
    return items


def good_add(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items


print(bad_add("a"), bad_add("b"))      # the calls share one list!
print(good_add("a"), good_add("b"))    # each call gets its own

# --- Shallow and deep copies ---
grid = [[0, 0], [0, 0]]
shallow = grid.copy()
deep = copy.deepcopy(grid)
grid[0][0] = 9
print("Shallow copy:", shallow)        # the rows are shared, so it changed
print("Deep copy:   ", deep)           # completely separate

# --- Only immutable things can be dictionary keys ---
treasure = {(2, 3): "gold"}            # a tuple works
try:
    treasure[[4, 5]] = "silver"        # a list doesn't
except TypeError as error:
    print("Not allowed:", error)

# TRY IT 1: change b = a to b = a.copy(). Predict the output first.
# TRY IT 2: call bad_add("c") once more. What does it return?
# TRY IT 3: draw the labels and lists for a, b and c on paper.
