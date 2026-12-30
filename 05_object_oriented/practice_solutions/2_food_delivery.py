"""Module 5 practice 2: Food delivery app"""

from enum import Enum


class Status(Enum):
    PLACED = 1
    COOKING = 2
    ON_THE_WAY = 3
    DELIVERED = 4


class MenuItem:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name} ${self.price:.2f}"


class Order:
    """An order HAS items. That is composition, not inheritance."""

    FREE_DELIVERY_FROM = 20
    DELIVERY_COST = 3

    def __init__(self, customer):
        self.customer = customer
        self.items = []
        self.status = Status.PLACED

    def add(self, item):
        if self.status != Status.PLACED:
            raise ValueError("the kitchen has already started")
        self.items.append(item)

    def next_status(self):
        if self.status == Status.DELIVERED:
            raise ValueError("the order was already delivered")
        self.status = Status(self.status.value + 1)     # find the next one by value

    @property
    def total(self):
        food = sum(item.price for item in self.items)
        if food >= self.FREE_DELIVERY_FROM:
            return food
        return food + self.DELIVERY_COST

    def __len__(self):
        return len(self.items)

    def __str__(self):
        return f"Order for {self.customer}: {len(self)} items, ${self.total:.2f}, {self.status.name}"


def main():
    order = Order("Maya")
    order.add(MenuItem("Pizza", 9.50))
    order.add(MenuItem("Pasta", 4.50))
    print(order)
    for item in order.items:
        print(" ", item)

    order.next_status()
    print("Status is now", order.status.name)
    try:
        order.add(MenuItem("Cola", 2))
    except ValueError as error:
        print("Refused:", error)

    order.next_status()
    order.next_status()
    print(order)
    try:
        order.next_status()
    except ValueError as error:
        print("Refused:", error)


if __name__ == "__main__":
    main()
