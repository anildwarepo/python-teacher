"""SOLUTIONS: try every exercise yourself before you read this file!"""

# Exercise 1: brackets make the adding happen before the dividing.
score_a = 70
score_b = 85
average = (score_a + score_b) / 2

# Exercise 2: // gives the whole part and % gives the remainder.
sweets = 50
friends = 8
each_gets = sweets // friends
left_over = sweets % friends

# Exercise 3: side * side is also correct.
side = 9
area = side ** 2

# Exercise 4: an even number has no remainder when divided by 2.
number = 38
is_even = number % 2 == 0

# Exercise 5: without brackets, Python does "and" before "or", so a short
# person with a pass would be allowed on!
height = 145
has_ticket = False
has_pass = True
can_ride = height >= 140 and (has_ticket or has_pass)
