"""LESSON 2.2: Loops"""

# --- for with range ---
for number in range(1, 6):
    print(number, end=" ")
print()    # an empty print starts a new line

# --- Counting down ---
for number in range(3, 0, -1):
    print(number, end="... ")
print("Lift off!")

# --- for with text ---
for letter in "code":
    print(letter.upper(), end="-")
print()

# --- The accumulator pattern ---
total = 0
for number in range(1, 11):
    total += number
print("1 to 10 adds up to", total)

# --- Counting with an if inside the loop ---
vowels = 0
for letter in "programming is fun":
    if letter in "aeiou":
        vowels += 1
print("Vowels:", vowels)

# --- while: repeat until something changes ---
money = 0
weeks = 0
while money < 50:
    money += 12
    weeks += 1
print(f"Saving 12 a week, you reach 50 after {weeks} weeks")

# --- break and continue ---
for number in range(1, 100):
    if number % 2 == 0:
        continue          # skip even numbers
    if number > 9:
        break             # stop completely
    print(number, end=" ")
print()

# --- A loop inside a loop ---
for row in range(1, 4):
    for column in range(1, 4):
        print(f"{row * column:3}", end="")   # :3 means 3 characters wide
    print()

# TRY IT 1: print the 7 times table with a for loop.
# TRY IT 2: change the while loop to save 5 a week.
# TRY IT 3: make the last example a 10 x 10 multiplication table.
