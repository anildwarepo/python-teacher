"""LESSON 1.5: Input and output

This program asks you questions. Type an answer and press Enter.
"""

# --- Asking for text ---
name = input("What is your name? ")
print(f"Nice to meet you, {name}!")

# --- Asking for a number ---
# input() always gives a string, so we convert it with int().
age = int(input("How old are you? "))
print(f"Next year you will be {age + 1}.")
print(f"You have been alive for about {age * 365} days.")

# --- Print options ---
print("2026", "12", "25", sep="-")
print("Loading", end="... ")
print("done!")

# --- Neat numbers ---
price = 4.5
print(f"Price: ${price:.2f}")

# TRY IT 1: ask for a favourite food too, and use it in a sentence.
# TRY IT 2: type a word when it asks for your age. Which error do you get?
#           (You will learn to handle this in Module 2.)
# TRY IT 3: write your own program in a new file called my_chat.py that asks
#           three questions and prints a short story using the answers.
