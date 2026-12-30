"""LESSON 5.6: Enums"""

from enum import Enum


class Light(Enum):
    RED = 1
    YELLOW = 2
    GREEN = 3


# --- Reading one ---
light = Light.RED
print(light, light.name, light.value)

# --- Comparing ---
print(light == Light.RED)        # True
print(light == 1)                # False: an enum member is not its value


# --- Using it to make decisions ---
def what_to_do(light):
    if light == Light.GREEN:
        return "Go"
    if light == Light.YELLOW:
        return "Get ready to stop"
    return "Stop"


for choice in Light:             # goes through every member, in order
    print(choice.name, "->", what_to_do(choice))

# --- Finding a member ---
print(Light(3))                  # by value
print(Light["YELLOW"])           # by name
try:
    Light["PINK"]
except KeyError:
    print("There is no PINK light")


# --- Values can be text, and enums can have methods ---
class Size(Enum):
    SMALL = "S"
    MEDIUM = "M"
    LARGE = "L"

    def price(self):
        prices = {Size.SMALL: 3, Size.MEDIUM: 4, Size.LARGE: 5}
        return prices[self]


order = Size("M")                # a customer typed M
print(f"One {order.name.lower()} drink costs ${order.price()}")

# TRY IT 1: add FLASHING = 4 to Light. What does what_to_do return for it?
# TRY IT 2: misspell Light.GREEN in what_to_do and read the error.
# TRY IT 3: make an enum for the days of the week, and print only the weekend.
