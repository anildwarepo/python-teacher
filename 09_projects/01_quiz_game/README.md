# Project 1: Quiz game

Build a quiz that loads questions from a JSON file, keeps score, and remembers the best score.

```
Welcome to the quiz!

Question 1 of 5: What does len("cat") return?
  1. 2
  2. 3
  3. cat
Your answer: 2
Correct!
...
You scored 4 out of 5 (80%).
New high score!
```

## What to build

1. `load_questions`: read `questions.json`
2. `ask_number`: keep asking until the player types a number that is allowed
3. `ask_question`: show one question and return True if the answer is right
4. `load_high_score` and `save_high_score`: use the file `my_high_score.json`
5. `main`: put it all together, with the questions in a random order

## You're finished when

- [ ] typing `hello` or `99` as an answer doesn't crash the game
- [ ] the questions come in a different order each time
- [ ] the high score is still there when you run it again
- [ ] it works even if `my_high_score.json` doesn't exist yet

## Make it yours

- Add 10 questions about something you love (just edit the JSON file!)
- Add categories, and let the player choose one
- Give more points for harder questions
- Save the player's name with the high score
