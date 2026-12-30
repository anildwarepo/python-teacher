"""Module 2 practice 1: Cinema ticket machine"""


def ask_whole_number(question):
    """Keep asking until the user types a whole number."""
    while True:
        try:
            return int(input(question))
        except ValueError:
            print("Please type a whole number.")


def ticket_price(age):
    if age < 5:
        return 0
    elif age < 18:
        return 8
    elif age < 65:
        return 12
    return 7


def main():
    people = ask_whole_number("How many people? ")
    total = 0
    for person in range(1, people + 1):
        age = ask_whole_number(f"Age of person {person}? ")
        price = ticket_price(age)
        print(f"  Ticket: ${price}")
        total += price

    if people >= 4:
        print("Group discount: 10% off")
        total = total * 0.90
    print(f"Total: ${total:.2f}")


if __name__ == "__main__":
    main()
