"""LESSON 6.3: JSON"""

import json
from pathlib import Path

FOLDER = Path(__file__).parent
OUTPUT = FOLDER / "output"
OUTPUT.mkdir(exist_ok=True)

# --- Loading a file ---
with open(FOLDER / "game.json", encoding="utf-8") as file:
    game = json.load(file)

print(type(game))                          # an ordinary dictionary!
print(game["title"], game["multiplayer"])
for player in game["players"]:
    print(f"{player['name']} (level {player['level']}) has {len(player['items'])} items")

# --- Changing it and saving a new file ---
game["players"][1]["items"].append("shield")
game["difficulty"] = "hard"
with open(OUTPUT / "game_saved.json", "w", encoding="utf-8") as file:
    json.dump(game, file, indent=2)

# --- JSON as a string: this is what websites send ---
text = json.dumps({"ok": True, "score": None})
print(text)                                # {"ok": true, "score": null}
print(json.loads(text))

# --- Bad JSON ---
try:
    json.loads("{'name': 'Ana'}")          # single quotes aren't allowed
except json.JSONDecodeError as error:
    print("Bad JSON:", error)


# --- Saving your own objects: turn them into dictionaries ---
class Hero:
    def __init__(self, name, level):
        self.name = name
        self.level = level

    def to_dict(self):
        return {"name": self.name, "level": self.level}

    @classmethod                           # called on the class: Hero.from_dict(...)
    def from_dict(cls, data):              # cls is the class itself
        return cls(data["name"], data["level"])


saved = json.dumps(Hero("Maya", 9).to_dict())
hero = Hero.from_dict(json.loads(saved))
print("Loaded hero:", hero.name, hero.level)

# TRY IT 1: open output/game_saved.json and compare it with game.json.
# TRY IT 2: remove indent=2 and look at the file again.
# TRY IT 3: write a JSON file about your family or pets, and load it.
