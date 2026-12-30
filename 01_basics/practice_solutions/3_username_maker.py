"""Module 1 practice 3: Username maker"""

first = input("First name? ").strip().title()
last = input("Last name? ").strip().title()
year = input("Birth year? ").strip()          # stays as text, so we can slice it

username = (first[0] + last + year[-2:]).lower()

print(f"Welcome, {first} {last}!")
print(f"Your username is {username} ({len(username)} characters)")
