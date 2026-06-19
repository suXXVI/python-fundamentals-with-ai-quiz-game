quiz_questions = [
    {"question": "What is the capital of France?", "answer": "paris"},
    {"question": "What planet is known as the Red Planet?", "answer": "mars"},
    {"question": "What is the largest mammal in the world?", "answer": "blue whale"},
    {"question": "How many continents are there on Earth?", "answer": "7"},
    {"question": "What gas do plants absorb from the atmosphere?", "answer": "carbon dioxide"},
]

# Verify the question data is structured correctly before building the game
for item in quiz_questions:
    print(f"Question: {item['question']}")
    print(f"Answer: {item['answer']}")
    print()

current_score = 0
total_questions = len(quiz_questions)


def update_score(score):
    """
    Increment the current score by one point.

    Parameters:
        score: The current score before the increment

    Returns:
        The updated score after adding one point
    """
    return score + 1


def get_answer_feedback(is_correct):
    """
    Return a feedback message based on whether the answer was correct.

    Parameters:
        is_correct: A boolean indicating whether the player's answer was correct

    Returns:
        A string with encouraging or corrective feedback
    """
    if is_correct:
        return "Correct! Well done."
    else:
        return "Incorrect. Better luck next time!"


def get_final_result(final_score, num_questions):
    """
    Determine a result message based on the player's final score percentage.

    Parameters:
        final_score: The number of questions answered correctly
        num_questions: The total number of questions in the quiz

    Returns:
        A string summarizing the player's overall performance
    """
    percentage = (final_score / num_questions) * 100

    if percentage == 100:
        return "Outstanding!"
    elif percentage >= 80:
        return "Great job!"
    elif percentage >= 60:
        return "Good effort!"
    else:
        return "Keep practising!"


def display_welcome():
    """Print a welcome banner showing the quiz title and number of questions."""
    print("=" * 40)
    print("Welcome to the Python Quiz Game!")
    print(f"Number of questions: {total_questions}")
    print("=" * 40)


def run_quiz(quiz_questions):
    """
    Run the main quiz loop, asking each question and tracking the score.

    Parameters:
        quiz_questions: A list of dictionaries, each containing a
            "question" key and an "answer" key

    Returns:
        None. Prints feedback for each question and a final results summary.
    """
    global current_score

    for index, question_data in enumerate(quiz_questions, start=1):
        print(f"\nQuestion {index}: {question_data['question']}")
        player_answer = input("Your answer: ")

        if player_answer.lower() == question_data["answer"]:
            print(get_answer_feedback(True))
            current_score = update_score(current_score)
        else:
            print(get_answer_feedback(False))

    print()
    print("=" * 40)
    print(f"Final Score: {current_score}/{total_questions}")
    print(get_final_result(current_score, total_questions))


display_welcome()
run_quiz(quiz_questions)

