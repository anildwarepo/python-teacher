"""LESSON 5.2: Special methods"""


class Money:
    """An amount of money."""

    symbol = "$"           # class attribute: shared by every Money object

    def __init__(self, amount):
        self.amount = amount

    def __str__(self):
        return f"{self.symbol}{self.amount:.2f}"

    def __repr__(self):
        return f"Money({self.amount})"

    def __eq__(self, other):
        return self.amount == other.amount

    def __lt__(self, other):
        return self.amount < other.amount

    def __add__(self, other):
        return Money(self.amount + other.amount)


lunch = Money(6.5)
snack = Money(2)

print(lunch)                         # uses __str__
print([lunch, snack])                # lists use __repr__
print(lunch + snack)                 # uses __add__
print(snack == Money(2))             # uses __eq__
print(sorted([lunch, snack, Money(4)]))   # uses __lt__


class Playlist:
    def __init__(self, name):
        self.name = name
        self.songs = []

    def add(self, song):
        self.songs.append(song)

    def __len__(self):
        return len(self.songs)

    def __contains__(self, song):    # used by the word "in"
        return song in self.songs


mix = Playlist("Road trip")
mix.add("Blue Sky")
mix.add("Night Drive")
print(len(mix), "Blue Sky" in mix)

# TRY IT 1: delete __str__ from Money. What does print(lunch) use now?
# TRY IT 2: change symbol to "€".
# TRY IT 3: add __str__ to Playlist so it prints "Road trip (2 songs)".
