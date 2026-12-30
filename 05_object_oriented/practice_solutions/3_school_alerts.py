"""Module 5 practice 3: School alerts"""

from abc import ABC, abstractmethod


class Alert(ABC):
    """Every kind of alert must be able to send a message."""

    def __init__(self, address):
        self.address = address

    @abstractmethod
    def send(self, message):
        ...


class EmailAlert(Alert):
    def send(self, message):
        print(f"EMAIL to {self.address}: Dear family, {message}")


class TextAlert(Alert):
    LIMIT = 30

    def send(self, message):
        if len(message) > self.LIMIT:
            message = message[:self.LIMIT - 3] + "..."     # leave room for the dots
        print(f"TEXT to {self.address}: {message}")


class AppAlert(Alert):
    def send(self, message):
        print(f"APP to user {self.address}: [!] {message}")


def send_all(alerts, message):
    for alert in alerts:
        alert.send(message)          # each kind knows what to do
    print(f"Sent {len(alerts)} alerts")


def main():
    families = [EmailAlert("ana@example.com"), TextAlert("555-0101"), AppAlert(42)]
    send_all(families, "School is closed tomorrow because of heavy snow.")


if __name__ == "__main__":
    main()
