"""Module 5 practice 1: Virtual pet"""


def keep_in_range(number):
    """Return the number, but never below 0 or above 10."""
    return max(0, min(10, number))


class Pet:
    def __init__(self, name):
        self.name = name
        self._hunger = 5
        self._happiness = 5

    def _change(self, hunger, happiness):
        # Every change goes through here, so the limits always apply.
        self._hunger = keep_in_range(self._hunger + hunger)
        self._happiness = keep_in_range(self._happiness + happiness)

    def feed(self):
        self._change(hunger=-3, happiness=0)

    def play(self):
        self._change(hunger=1, happiness=3)

    def wait(self):
        self._change(hunger=2, happiness=-2)

    @property
    def mood(self):
        if self._hunger >= 9:
            return "starving"
        if self._happiness <= 3:
            return "sad"
        if self._happiness >= 7:
            return "happy"
        return "okay"

    def __str__(self):
        return f"{self.name} is {self.mood} (hunger {self._hunger}, happiness {self._happiness})"


def main():
    pet = Pet("Pixel")
    actions = {"1": pet.feed, "2": pet.play, "3": pet.wait}      # methods are values too
    while True:
        print(pet)
        choice = input("1. Feed  2. Play  3. Wait  4. Quit\nChoose: ").strip()
        if choice == "4":
            break
        if choice in actions:
            actions[choice]()
        else:
            print("Please choose from 1 to 4.")


if __name__ == "__main__":
    main()
