"""LESSON 2.4: main() and organising a program"""

import game_tools                      # our own file, in this folder
from game_tools import health_bar      # borrow one function by name


def attack_monster(health, attack):
    """Return the monster's health after one attack."""
    health -= game_tools.damage(attack, defence=2)
    if health < 0:
        health = 0
    return health


def main():
    """Tell the story of the program from start to finish."""
    health = 10
    print("Monster:", health_bar(health))
    while health > 0:
        health = attack_monster(health, attack=5)
        print("Monster:", health_bar(health))
    print("You win!")


print("__name__ is", __name__)

if __name__ == "__main__":
    main()

# TRY IT 1: run game_tools.py by itself. Its test lines run. Why didn't they
#           appear when you ran lesson.py?
# TRY IT 2: delete the last two lines of code and run this file. What happens?
# TRY IT 3: add a function to game_tools.py and use it here.
