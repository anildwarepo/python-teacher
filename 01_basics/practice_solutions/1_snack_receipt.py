"""Module 1 practice 1: Snack stand receipt"""

snack = input("Snack? ").strip().title()
price = float(input("Price of one? "))       # float, because prices have decimals
quantity = int(input("How many? "))          # int, because you can't buy half

subtotal = price * quantity
tax = subtotal * 0.10
total = subtotal + tax

print()
print("--- RECEIPT ---")
print(f"{snack} x {quantity}")
print(f"Subtotal: ${subtotal:.2f}")
print(f"Tax:      ${tax:.2f}")
print(f"Total:    ${total:.2f}")
