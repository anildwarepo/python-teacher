"""Module 3 practice 1: School shop stock"""


def ask_whole_number(question):
    while True:
        try:
            number = int(input(question))
        except ValueError:
            print("Please type a whole number.")
            continue
        if number > 0:
            return number
        print("Please type a number above 0.")


def sell(stock, item, amount):
    if item not in stock:
        print(f"We don't sell {item}.")
    elif amount > stock[item]:
        print(f"Sorry, there are only {stock[item]}.")
    else:
        stock[item] -= amount
        print(f"Sold {amount} {item}.")
        if stock[item] <= 3:
            print(f"Warning: only {stock[item]} left!")


def main():
    stock = {"pencil": 10, "notebook": 5, "eraser": 8}     # item -> how many
    while True:
        print("\n1. Show stock  2. Sell  3. Restock  4. Quit")
        choice = input("Choose: ").strip()
        if choice == "1":
            for item, amount in stock.items():
                print(f"  {item}: {amount}")
        elif choice == "2":
            item = input("Item? ").strip().lower()
            sell(stock, item, ask_whole_number("How many? "))
        elif choice == "3":
            item = input("Item? ").strip().lower()
            amount = ask_whole_number("How many? ")
            stock[item] = stock.get(item, 0) + amount       # works for new items too
            print(f"Now there are {stock[item]} {item}.")
        elif choice == "4":
            break
        else:
            print("Please choose from 1 to 4.")


if __name__ == "__main__":
    main()
