"""LESSON 5.1: Classes and objects"""


class Dog:
    """A dog with a name and an age."""

    def __init__(self, name, age):
        # This runs automatically every time a new Dog is made.
        self.name = name
        self.age = age
        self.tricks = []          # every dog starts with its own empty list

    def bark(self):
        return f"{self.name} says woof!"

    def learn(self, trick):
        self.tricks.append(trick)

    def birthday(self):
        self.age += 1


# --- Making objects ---
rex = Dog("Rex", 3)
bella = Dog("Bella", 5)

# --- Attributes ---
print(rex.name, rex.age)
print(bella.name, bella.age)

# --- Methods ---
print(rex.bark())
print(bella.bark())

# --- Each object has its own data ---
rex.learn("sit")
rex.learn("roll over")
rex.birthday()
print(rex.name, rex.age, rex.tricks)
print(bella.name, bella.age, bella.tricks)     # Bella didn't change

# --- A list of objects ---
dogs = [rex, bella, Dog("Milo", 1)]
for dog in dogs:
    print(f"{dog.name} is {dog.age * 7} in dog years")

oldest = max(dogs, key=lambda dog: dog.age)
print("Oldest:", oldest.name)

# TRY IT 1: make a dog of your own and teach it a trick.
# TRY IT 2: add a method called describe that returns a sentence about the dog.
# TRY IT 3: remove self from bark's brackets and read the error.
