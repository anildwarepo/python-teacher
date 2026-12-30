"""Module 6 practice 3: Contact book"""

import json
from pathlib import Path

FILE = Path(__file__).parent / "my_contacts.json"


def load():
    try:
        with open(FILE, encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}


def save(contacts):
    with open(FILE, "w", encoding="utf-8") as file:
        json.dump(contacts, file, indent=2)


def show(name, details):
    print(f"{name}: {details['phone']} ({', '.join(details['hobbies'])})")


def main():
    contacts = load()       # name -> {"phone": "...", "hobbies": [...]}
    while True:
        print("\n1. List  2. Add  3. Find  4. Delete  5. Quit")
        choice = input("Choose: ").strip()
        if choice == "1":
            for name in sorted(contacts):
                show(name, contacts[name])
        elif choice == "2":
            name = input("Name? ").strip().title()
            phone = input("Phone? ").strip()
            typed = input("Hobbies, with commas between? ")
            hobbies = [hobby.strip() for hobby in typed.split(",") if hobby.strip()]
            contacts[name] = {"phone": phone, "hobbies": hobbies}
            save(contacts)
        elif choice == "3":
            part = input("Name? ").strip().lower()
            for name, details in contacts.items():
                if part in name.lower():
                    show(name, details)
        elif choice == "4":
            name = input("Name? ").strip().title()
            if name in contacts:
                del contacts[name]
                save(contacts)
                print(f"Deleted {name}.")
            else:
                print(f"There is nobody called {name}.")
        elif choice == "5":
            break
        else:
            print("Please choose from 1 to 5.")


if __name__ == "__main__":
    main()
