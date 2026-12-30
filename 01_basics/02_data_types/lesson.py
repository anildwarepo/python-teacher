"""LESSON 1.2: Data types"""

age = 13              # int: a whole number
height = 1.62         # float: a decimal number
name = "Leo"          # str: text
likes_pizza = True    # bool: True or False
middle_name = None    # None: no value

print(age, type(age))
print(height, type(height))
print(name, type(name))
print(likes_pizza, type(likes_pizza))
print(middle_name, type(middle_name))

# --- The type changes what + does ---
print(5 + 5)          # 10
print("5" + "5")      # 55

# --- Converting between types ---
text_number = "12"
real_number = int(text_number)
print(real_number + 1)              # 13

print("I am " + str(age))           # str() lets us join a number to text
print(float("2.5") * 2)             # 5.0

print(int(3.9))                     # 3, because int() chops
print(round(3.9))                   # 4, because round() rounds
print(round(3.14159, 2))            # 3.14, rounded to 2 decimal places

# --- Dividing always gives a float ---
print(10 / 2, type(10 / 2))         # 5.0

# --- A surprise about decimals ---
# Computers store decimals approximately, so tiny errors appear.
print(0.1 + 0.2)                    # 0.30000000000000004
print(round(0.1 + 0.2, 2))          # 0.3

# TRY IT 1: predict type("True") and type(True), then print them.
# TRY IT 2: print "5" * 3 and 5 * 3. What is the difference?
# TRY IT 3: run "5" + 5, read the error, then fix it in two different ways.
