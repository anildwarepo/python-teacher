"""Module 2 practice 2: Savings planner"""


def ask_amount(question):
    while True:
        try:
            return float(input(question))
        except ValueError:
            print("Please type a number.")


def main():
    price = ask_amount("Price? ")
    money = ask_amount("How much do you have now? ")
    weekly = ask_amount("Savings each week? ")

    if money >= price:
        print("You can buy it now!")
        return                      # leaves main early
    if weekly <= 0:
        print("You need to save something each week to get there.")
        return

    weeks = 0
    while money < price:
        money += weekly
        weeks += 1
        print(f"Week {weeks}: ${money:.2f}")
    print(f"You can buy it after {weeks} weeks, with ${money - price:.2f} left over.")


if __name__ == "__main__":
    main()
