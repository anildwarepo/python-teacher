"""PROJECT 1: Quiz game (starter)

Fill in the TODOs in order. Run the program after each one.
"""

import json
import random
from pathlib import Path

FOLDER = Path(__file__).parent
QUESTIONS_FILE = FOLDER / "questions.json"
HIGH_SCORE_FILE = FOLDER / "my_high_score.json"


def load_questions():
    """Return the list of questions from the JSON file."""
    # TODO 1: open QUESTIONS_FILE and return json.load(file)
    return []


def ask_number(prompt, highest):
    """Keep asking until the player types a number from 1 to highest."""
    # TODO 2: use while True, try and except ValueError
    return 1


def ask_question(question):
    """Show one question. Return True if the player gets it right."""
    # question looks like:
    #   {"question": "...", "choices": ["a", "b", "c"], "answer": 2}
    # TODO 3: print the question, print the choices numbered from 1,
    #         use ask_number, and compare the result with question["answer"]
    return False


def load_high_score():
    """Return the saved high score, or 0 if there isn't one."""
    # TODO 4: load HIGH_SCORE_FILE, which looks like {"high_score": 3}
    return 0


def save_high_score(score):
    """Save the high score."""
    # TODO 5: save {"high_score": score}


def main():
    print("Welcome to the quiz!")
    questions = load_questions()
    print(f"I loaded {len(questions)} questions.")
    # TODO 6: shuffle the questions with random.shuffle
    # TODO 7: ask each one and count the correct answers
    # TODO 8: print the score, and save it if it beats the high score


if __name__ == "__main__":
    main()
