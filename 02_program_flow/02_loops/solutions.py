"""SOLUTIONS: try every exercise yourself before you read this file!"""

# Exercise 1: n + 1, because range stops before its last number.
def sum_to(n):
    total = 0
    for number in range(1, n + 1):
        total += number
    return total


# Exercise 2
def count_letter(text, letter):
    count = 0
    for character in text:
        if character == letter:
            count += 1
    return count


# Exercise 3: putting each new letter at the FRONT reverses the order.
def backwards(text):
    answer = ""
    for letter in text:
        answer = letter + answer
    return answer


# Exercise 4
def days_to_goal(money, goal):
    days = 0
    while money < goal:
        money *= 2
        days += 1
    return days


# Exercise 5: look for any number that divides n. If we find one, we can stop.
# If the loop finishes without finding one, n is prime.
def is_prime(n):
    if n < 2:
        return False
    for divider in range(2, n):
        if n % divider == 0:
            return False
    return True
