"""Module 2 practice 3: Password checker"""


def has_number(password):
    for letter in password:
        if letter in "0123456789":
            return True
    return False


def has_capital(password):
    for letter in password:
        if letter in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
            return True
    return False


def is_strong(password):
    """Print every problem. Return True if there are none."""
    strong = True
    # Separate ifs, not elif, because we want to report every problem.
    if len(password) < 8:
        print("  - Use at least 8 characters")
        strong = False
    if not has_number(password):
        print("  - Add a number")
        strong = False
    if not has_capital(password):
        print("  - Add a capital letter")
        strong = False
    return strong


def main():
    tries = 1
    while not is_strong(input("Choose a password: ")):
        tries += 1
    print(f"Strong password! That took {tries} tries.")


if __name__ == "__main__":
    main()
