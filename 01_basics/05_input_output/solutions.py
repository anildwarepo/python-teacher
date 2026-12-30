"""SOLUTIONS: try every exercise yourself before you read this file!"""

# Exercise 1: convert to int before doing maths.
typed_year = "2013"
age_in_2030 = 2030 - int(typed_year)

# Exercise 2: the $ is just text. .2f means two decimal places.
price = 7.5
price_text = f"${price:.2f}"

# Exercise 3: both need converting.
typed_width = "6"
typed_height = "4"
area = int(typed_width) * int(typed_height)

# Exercise 4
total = 12.3456
total_text = f"Total: {total:.2f}"

# Exercise 5: do it in small steps with clear names.
typed_celsius = "21.5"
celsius = float(typed_celsius)
fahrenheit = celsius * 9 / 5 + 32
weather = f"{celsius:.1f}C is {fahrenheit:.1f}F"
