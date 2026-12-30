"""LESSON 1.0: How Python works, and what it's for

You don't need to understand every line yet. Run it, and match each line of
output with the code that made it. Each idea has its own lesson later.
"""

import sys

# --- Python runs from top to bottom ---
print("1. This line runs first")
print("2. This line runs second")

# --- Lines starting with # are skipped ---
# print("You will never see this")

# --- The right side is worked out first, then the result is used ---
print("3. Two plus three is", 2 + 3)

# --- Brackets are worked out from the inside to the outside ---
print("4. The word python has", len("python"), "letters")

# --- Python remembers names as it goes along ---
points = 10
print("5. Points:", points)
points = 25
print("6. Points now:", points)      # line 5 was already printed: it can't change

# --- Which Python is running this? ---
print("7. Your Python version is", sys.version.split()[0])

# --- A tiny taste of the real world ---
print()
print("SPORTS: who scored the most?")
goals = {"Ana": 12, "Ben": 9, "Cy": 15}
print("  Top scorer:", max(goals, key=goals.get))

print("MUSIC: how long is my playlist?")
seconds = [215, 187, 242]
print("  About", round(sum(seconds) / 60), "minutes")

print("SCIENCE: how far away is the Moon, at the speed of light?")
print("  About", round(384_400 / 299_792, 1), "seconds")

print("BORING JOBS: make 3 file names")
for number in range(1, 4):
    print(f"  holiday_photo_{number}.jpg")

# TRY IT 1: swap the first two print lines. What changes?
# TRY IT 2: run crash_halfway.py, then cannot_start.py. How are they different?
# TRY IT 3: type python3 in the terminal and use the >>> prompt as a
#           calculator. Type exit() to leave.
