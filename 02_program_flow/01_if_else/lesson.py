"""LESSON 2.1: Making decisions with if"""

# --- A simple choice ---
temperature = 33
if temperature > 30:
    print("It's hot! Drink water.")
print("This line always runs, because it is not indented.")

# --- Two paths ---
password = "dragon"
if password == "dragon":
    print("Welcome in")
else:
    print("Wrong password")

# --- Many paths: only the first true one runs ---
score = 78
if score >= 90:
    grade = "A"
elif score >= 75:
    grade = "B"
elif score >= 50:
    grade = "C"
else:
    grade = "Try again"
print(f"A score of {score} gets: {grade}")

# --- Combining conditions ---
is_weekend = True
homework_done = False
if is_weekend and homework_done:
    print("Game time!")
elif is_weekend:
    print("Finish your homework, then play.")
else:
    print("School day.")

# --- Empty things count as False ---
nickname = ""
if nickname:
    print(f"Hi {nickname}")
else:
    print("You have no nickname")

# --- A look at the shape used in the exercises ---
def is_hot(temperature):
    if temperature > 30:
        return True
    return False

print(is_hot(35), is_hot(10))

# TRY IT 1: change score to 95, 75 and 20. Predict each grade first.
# TRY IT 2: swap the first two checks (90 and 75). Which score is now wrong?
# TRY IT 3: remove a colon and read the error message.
