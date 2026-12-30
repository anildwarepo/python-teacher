"""LESSON 5.4: Inheritance"""


class Character:
    """The parent class: things that every character has."""

    def __init__(self, name, health):
        self.name = name
        self.health = health

    def attack(self):
        return 5

    def describe(self):
        return f"{self.name} ({self.health} health)"


class Warrior(Character):
    def attack(self):                      # override: replace the parent's version
        return 12


class Wizard(Character):
    def __init__(self, name, health, mana):
        super().__init__(name, health)     # the parent does its part
        self.mana = mana                   # and we add ours

    def attack(self):
        if self.mana >= 10:
            self.mana -= 10
            return 25
        return super().attack()            # no mana: use the parent's attack

    def describe(self):
        return super().describe() + f" ({self.mana} mana)"


villager = Character("Tom", 20)
warrior = Warrior("Brienne", 100)
wizard = Wizard("Merla", 60, mana=15)

for character in [villager, warrior, wizard]:
    print(character.describe(), "attacks for", character.attack())

print("Merla again:", wizard.attack(), "with", wizard.mana, "mana left")

# --- Asking about types ---
print(isinstance(wizard, Wizard))        # True
print(isinstance(wizard, Character))     # True: a wizard is a character
print(isinstance(villager, Wizard))      # False


# --- Composition: "has a" ---
class Engine:
    def __init__(self, power):
        self.power = power


class Car:
    def __init__(self, model, engine):
        self.model = model
        self.engine = engine               # a car HAS an engine


car = Car("Zippy", Engine(120))
print(car.model, car.engine.power)

# TRY IT 1: add an Archer class with its own attack.
# TRY IT 2: remove super().__init__(...) from Wizard and read the error.
# TRY IT 3: make a Healer with a heal(other) method that adds health.
