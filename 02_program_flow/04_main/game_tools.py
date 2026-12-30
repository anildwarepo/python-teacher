"""Helper functions for a small game. lesson.py imports this file."""


def damage(attack, defence):
    """Return the damage done. It can never be below 0."""
    if attack > defence:
        return attack - defence
    return 0


def health_bar(health):
    """Return a bar such as ###------- for a health from 0 to 10."""
    return "#" * health + "-" * (10 - health)


if __name__ == "__main__":
    # This only runs when you run game_tools.py directly.
    print("Testing damage:", damage(5, 2))
    print("Testing health_bar:", health_bar(3))
