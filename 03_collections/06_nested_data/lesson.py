"""LESSON 3.6: Nested data"""

from pprint import pprint      # "pretty print" shows nested data neatly

students = [
    {"name": "Ana", "grades": [90, 85], "address": {"city": "Lima"}},
    {"name": "Ben", "grades": [70, 88], "address": {"city": "Oslo"}},
    {"name": "Cy", "grades": [95, 99], "address": {"city": "Lima"}},
]

# --- One step at a time ---
first = students[0]
print(first["name"])
print(first["grades"][1])
print(first["address"]["city"])

# --- Looping ---
for student in students:
    average = sum(student["grades"]) / len(student["grades"])
    print(f"{student['name']}: {average}")

# --- Searching ---
for student in students:
    if student["address"]["city"] == "Lima":
        print(student["name"], "lives in Lima")

# --- Changing ---
students[1]["grades"].append(100)
students.append({"name": "Dee", "grades": [], "address": {"city": "Rome"}})
pprint(students)

# --- A dictionary of dictionaries: quick lookup by name ---
pets = {
    "Rex": {"animal": "dog", "age": 4},
    "Tom": {"animal": "cat", "age": 7},
}
print(pets["Tom"]["age"])

# TRY IT 1: add yourself to students.
# TRY IT 2: print the city of the last student.
# TRY IT 3: describe your week as a dictionary: day -> list of classes.
