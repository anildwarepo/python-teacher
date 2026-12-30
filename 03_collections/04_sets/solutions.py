"""SOLUTIONS: try every exercise yourself before you read this file!"""

# Exercise 1
def count_unique(items):
    return len(set(items))


# Exercise 2: turn both into sets, then use &.
def in_both(list_a, list_b):
    return set(list_a) & set(list_b)


# Exercise 3: if the set is smaller, some items were duplicates.
def has_duplicates(items):
    return len(set(items)) < len(items)


# Exercise 4: sorted() works on a set and gives back a list.
def missing_guests(invited, came):
    return sorted(set(invited) - set(came))


# Exercise 5: if nothing is left after removing our letters, we used them all.
def uses_every_letter(sentence):
    alphabet = set("abcdefghijklmnopqrstuvwxyz")
    unused = alphabet - set(sentence.lower())
    return len(unused) == 0
