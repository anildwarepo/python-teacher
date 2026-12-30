"""SOLUTIONS: try every exercise yourself before you read this file!"""

# Exercise 1
def biggest_first(numbers):
    return sorted(numbers, reverse=True)


# Exercise 2: a slice is safe even if there are fewer than three scores.
def top_three(scores):
    return sorted(scores, reverse=True)[:3]


# Exercise 3: len, not len(), because we are giving away the function itself.
def by_length(words):
    return sorted(words, key=len)


# Exercise 4
def by_seconds(songs):
    return sorted(songs, key=lambda song: song["seconds"])


# Exercise 5: sorting a dictionary sorts its keys (the names here).
# The key function looks up each name's score.
def leaderboard(scores):
    return sorted(scores, key=lambda name: scores[name], reverse=True)
