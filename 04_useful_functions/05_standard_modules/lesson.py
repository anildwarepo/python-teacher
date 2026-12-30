"""LESSON 4.5: The standard library"""

import math
import random
import statistics
from collections import Counter, defaultdict
from datetime import date, timedelta

# --- random ---
random.seed(7)          # delete this line to get different results each time
print("Dice:", random.randint(1, 6))
print("Pick:", random.choice(["rock", "paper", "scissors"]))
cards = [1, 2, 3, 4, 5]
random.shuffle(cards)
print("Shuffled:", cards)
print("Two winners:", random.sample(["Ana", "Ben", "Cy", "Dee"], 2))

# --- math ---
print(math.sqrt(49), round(math.pi, 3))
print("Buses for 100 people, 40 seats each:", math.ceil(100 / 40))

# --- statistics ---
scores = [70, 80, 100]
print("Mean:", statistics.mean(scores), "Median:", statistics.median(scores))

# --- collections.Counter: counting made easy ---
votes = ["pizza", "tacos", "pizza", "sushi", "pizza"]
counts = Counter(votes)
print(counts["pizza"], counts.most_common(1))

# --- collections.defaultdict: grouping made easy ---
teams = defaultdict(list)       # a missing key starts as an empty list
for name, team in [("Ana", "red"), ("Ben", "blue"), ("Cy", "red")]:
    teams[team].append(name)
print(dict(teams))

# --- datetime ---
holiday = date(2026, 12, 25)
print(holiday.strftime("%A %d %B %Y"))
print("A week later:", holiday + timedelta(days=7))
days = (date(2027, 1, 1) - holiday).days
print("Days until New Year:", days)
print("Today is", date.today())

# TRY IT 1: roll two dice 10 times with a loop and print each total.
# TRY IT 2: work out how many days old you are.
# TRY IT 3: use Counter on a sentence to find the most common letter.
