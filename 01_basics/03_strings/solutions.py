"""SOLUTIONS: try every exercise yourself before you read this file!"""

word = "Dragon"

# Exercise 1: counting starts at 0.
first_letter = word[0]

# Exercise 2: methods need brackets at the end.
shout = word.upper()

# Exercise 3: positions 0, 1, 2 and 3. The slice stops before 4.
start = word[0:4]       # word[:4] is the same thing

# Exercise 4: remember the f before the quotes.
name = "Sam"
age = 14
sentence = f"{name} is {age} years old"

# Exercise 5: strip removes the spaces, then title fixes the capitals.
messy_name = "   aDA loVELace  "
clean_name = messy_name.strip().title()
