"""LESSON 1.4: Operators"""

# --- Maths ---
print(7 + 2, 7 - 2, 7 * 2)
print(7 / 2)       # 3.5
print(7 // 2)      # 3   whole part
print(7 % 2)       # 1   remainder
print(2 ** 5)      # 32  power

# --- Order matters ---
print(80 + 90 / 2)      # 125.0  only 90 is divided
print((80 + 90) / 2)    # 85.0   the real average

# --- // and % work well together ---
total_minutes = 135
hours = total_minutes // 60
minutes = total_minutes % 60
print(f"{total_minutes} minutes is {hours}h {minutes}m")

# --- Comparing ---
score = 72
print(score == 72)      # True
print(score != 72)      # False
print(score >= 50)      # True
print("apple" == "Apple")   # False: capitals count

# --- Combining comparisons ---
age = 13
has_ticket = True
print(age >= 12 and has_ticket)    # True: both are true
print(age >= 18 or has_ticket)     # True: one is enough
print(not has_ticket)              # False
print(13 <= age <= 19)             # True: is age between 13 and 19?

# TRY IT 1: change total_minutes to 200. Predict the answer first.
# TRY IT 2: which numbers from 1 to 5 give 0 for  number % 2 ?
# TRY IT 3: set has_ticket to False and predict all of the results.
