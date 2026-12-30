"""SOLUTIONS: try every exercise yourself before you read this file!"""

# Exercise 1
def all_names(students):
    names = []
    for student in students:
        names.append(student["name"])
    return names


# Exercise 2: return None goes AFTER the loop, when everyone has been checked.
def average_for(students, name):
    for student in students:
        if student["name"] == name:
            grades = student["grades"]
            return sum(grades) / len(grades)
    return None


# Exercise 3: student["grades"] is the real list, so append changes the data.
def add_grade(students, name, grade):
    for student in students:
        if student["name"] == name:
            student["grades"].append(grade)


# Exercise 4
def best_grades(students):
    best = {}
    for student in students:
        best[student["name"]] = max(student["grades"])
    return best


# Exercise 5: we don't need the names, only the inner dictionaries.
def inventory_value(inventory):
    total = 0
    for item in inventory.values():
        total += item["price"] * item["count"]
    return total
