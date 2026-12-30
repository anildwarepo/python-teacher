"""LESSON 5.3: Encapsulation"""


class BankAccount:
    """An account that never allows a bad balance."""

    def __init__(self, owner):
        self.owner = owner
        self._balance = 0            # private: use the methods instead

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self._balance += amount

    def withdraw(self, amount):
        if amount > self._balance:
            raise ValueError("not enough money")
        self._balance -= amount


account = BankAccount("Maya")
account.deposit(50)
account.withdraw(20)
print(account.owner, account.balance)      # a property needs no brackets

try:
    account.withdraw(1000)
except ValueError as error:
    print("Refused:", error)

try:
    account.balance = 1_000_000            # _ makes big numbers easier to read
except AttributeError:
    print("Nice try! balance can only be read.")


# --- A setter checks a new value before storing it ---
class Thermostat:
    def __init__(self):
        self._target = 20

    @property
    def target(self):
        return self._target

    @target.setter
    def target(self, degrees):
        if not 5 <= degrees <= 30:
            raise ValueError("choose from 5 to 30")
        self._target = degrees

    @property
    def fahrenheit(self):                  # worked out fresh every time
        return self._target * 9 / 5 + 32


heating = Thermostat()
heating.target = 22                        # this runs the setter
print(heating.target, heating.fahrenheit)
try:
    heating.target = 99
except ValueError as error:
    print("Refused:", error)
print("Still", heating.target)

# TRY IT 1: stop withdraw from accepting negative amounts.
# TRY IT 2: add a transfer(other_account, amount) method.
# TRY IT 3: add a history list that remembers every deposit and withdrawal.
