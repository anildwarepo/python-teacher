"""PROJECT 1: Quiz game (solution)"""

import json
import random
from pathlib import Path

FOLDER = Path(__file__).parent
QUESTIONS_FILE = FOLDER / "questions.json"
HIGH_SCORE_FILE = FOLDER / "my_high_score.json"


def load_questions():
    """Return the list of questions from the JSON file."""
    with open(QUESTIONS_FILE, encoding="utf-8") as file:
        return json.load(file)


def ask_number(prompt, highest):
    """Keep asking until the player types a number from 1 to highest."""
    while True:
        try:
            number = int(input(prompt))
        except ValueError:
            print("Please type a number.")
            continue
        if 1 <= number <= highest:
            return number
        print(f"Please choose from 1 to {highest}.")


def ask_question(question):
    """Show one question. Return True if the player gets it right."""
    print(question["question"])
    choices = question["choices"]
    for number, choice in enumerate(choices, start=1):
        print(f"  {number}. {choice}")

    if ask_number("Your answer: ", len(choices)) == question["answer"]:
        print("Correct!")
        return True
    # Answers count from 1, but list positions count from 0.
    print(f"Sorry, the answer was: {choices[question['answer'] - 1]}")
    return False


def load_high_score():
    """Return the saved high score, or 0 if there isn't one."""
    try:
        with open(HIGH_SCORE_FILE, encoding="utf-8") as file:
            return json.load(file)["high_score"]
    except FileNotFoundError:
        return 0


def save_high_score(score):
    """Save the high score."""
    with open(HIGH_SCORE_FILE, "w", encoding="utf-8") as file:
        json.dump({"high_score": score}, file)


def main():
    print("Welcome to the quiz!")
    questions = load_questions()
    random.shuffle(questions)

    score = 0
    for number, question in enumerate(questions, start=1):
        print(f"\nQuestion {number} of {len(questions)}: ", end="")
        if ask_question(question):
            score += 1

    percent = score / len(questions) * 100
    print(f"\nYou scored {score} out of {len(questions)} ({percent:.0f}%).")

    high_score = load_high_score()
    if score > high_score:
        print("New high score!")
        save_high_score(score)
    else:
        print(f"The high score is {high_score}.")


if __name__ == "__main__":
    main()
