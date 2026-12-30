"""SOLUTIONS: try every exercise yourself before you read this file!"""

# Exercise 1: capital T and no quotes.
is_student = True

# Exercise 2
typed_age = "13"
age = int(typed_age)

# Exercise 3: int() would crash here because of the decimal point.
typed_price = "4.75"
price = float(typed_price)

# Exercise 4: str() turns the number into text so that it can be joined.
word = "Level"
number = 9
label = word + " " + str(number)

# Exercise 5: work from the inside out. Convert, add, convert back.
first = "10"
second = "20"
total_text = str(int(first) + int(second))
