"""LESSON 8.1: NumPy arrays"""

import numpy as np

# --- Maths on everything at once ---
scores = np.array([70, 85, 90, 60])
print(scores + 5)
print(scores / 10)
print("A list repeats instead:", [70, 85] * 2)

# --- Summaries ---
print(scores.mean(), scores.max(), scores.min(), scores.sum())

# --- Filtering ---
print(scores > 75)                         # one True or False for each score
print(scores[scores > 75])
print("How many passed?", (scores > 75).sum())     # True counts as 1

# --- Two arrays together ---
prices = np.array([2.5, 4.0, 1.5])
amounts = np.array([2, 1, 4])
print("Cost of each:", prices * amounts)
print("Total:", (prices * amounts).sum())

# --- Making arrays ---
print(np.zeros(3))
print(np.arange(0, 10, 2))                 # like range
print(np.linspace(0, 1, 5))                # 5 evenly spaced numbers

# --- 2D: rows are students, columns are tests ---
grades = np.array([
    [90, 80, 70],
    [60, 75, 90],
])
print("Shape:", grades.shape)
print("Student 0, test 2:", grades[0, 2])
print("All of test 0:", grades[:, 0])
print("Average of each student:", grades.mean(axis=1))
print("Average of each test:", grades.mean(axis=0))

# TRY IT 1: add a third student to grades.
# TRY IT 2: raise every grade by 10%.
# TRY IT 3: find the scores between 65 and 88, using & and brackets.
