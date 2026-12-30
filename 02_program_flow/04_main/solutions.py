"""SOLUTIONS: try every exercise yourself before you read this file!"""

# Exercise 1
def total_price(price, quantity):
    return price * quantity


# Exercise 2: one function using another saves us writing the maths twice.
def receipt_line(item, price, quantity):
    return f"{item} x{quantity} = {total_price(price, quantity)}"


# Exercise 3: main prints. The helper functions return.
def main():
    print("My Shop")
    print(receipt_line("Pizza", 4, 2))
    print(receipt_line("Juice", 2, 3))


# Exercise 4: two underscores on each side of name and main.
if __name__ == "__main__":
    main()
