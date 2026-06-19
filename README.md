# Python Quiz Game

A command-line quiz game built as the capstone project for the **Python Fundamentals with AI** course. It demonstrates variables, data types, conditionals, loops, and functions working together in a single program.

## How to Play

Run the game from your terminal:

```bash
python3 quiz_game.py
```

You'll be asked 5 general knowledge questions. Type your answer and press Enter after each one. Answers are not case-sensitive. After the final question, your score and a performance summary will be displayed.

## How It Works

- `quiz_questions` — a list of dictionaries, each with a `question` and `answer` key
- `update_score(score)` — increments the score by one point
- `get_answer_feedback(is_correct)` — returns encouraging or corrective feedback based on whether the answer was right
- `get_final_result(final_score, num_questions)` — returns a summary message based on the player's percentage score
- `display_welcome()` — prints the welcome banner
- `run_quiz(quiz_questions)` — runs the main game loop, asking each question and tracking the score

## Concepts Demonstrated

- **Variables and data types** — strings, integers, booleans, lists, dictionaries
- **Operators** — arithmetic for score percentage, comparison for answer checking
- **Control flow** — `if / elif / else` for feedback and result messages
- **Loops** — `for` loop to iterate through all questions
- **Functions** — each piece of logic is broken into a small, well-documented function
- **Python conventions** — `snake_case` naming, docstrings, and descriptive variable names throughout

## Extending the Project

Some ideas for taking this further:

- Add a timer that limits how long the player has to answer each question
- Shuffle the question order randomly using Python's `random` module
- Add more questions to `quiz_questions`
- Create a high score tracker that saves the best score between runs
