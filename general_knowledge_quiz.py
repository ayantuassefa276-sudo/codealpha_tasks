
import random

questions = [
    {
        "question": "What is the largest planet in our solar system?",
        "options": ["A. Earth", "B. Jupiter", "C. Mars"],
        "answer": "B"
    },
    {
        "question": "How many continents are there?",
        "options": ["A. Seven", "B. Five", "C. Six"],
        "answer": "A"
    },
    {
        "question": "Which gas do humans need to breathe?",
        "options": ["A. Carbon dioxide", "B. Oxygen", "C. Nitrogen"],
        "answer": "B"
    },
    {
        "question": "What is the capital of Japan?",
        "options": ["A. Seoul", "B. Beijing", "C. Tokyo"],
        "answer": "C"
    },
    {
        "question": "Which is the largest ocean?",
        "options": ["A. Pacific Ocean", "B. Indian Ocean", "C. Atlantic Ocean"],
        "answer": "A"
    },
    {
        "question": "How many days are in a leap year?",
        "options": ["A. 365", "B. 366", "C. 364"],
        "answer": "B"
    },
    {
        "question": "Which animal is known as the king of the jungle?",
        "options": ["A. Elephant", "B. Tiger", "C. Lion"],
        "answer": "C"
    },
    {
        "question": "Which organ pumps blood around the body?",
        "options": ["A. Heart", "B. Brain", "C. Lungs"],
        "answer": "A"
    }
]


def check_answer(answer, correct_answer):
    return answer == correct_answer


def show_result(name, score, total):
    print("\n========== FINAL RESULTS ==========")
    print("Player:", name)
    print("Score:", score, "/", total)

    percentage = (score / total) * 100
    print("Percentage:", round(percentage), "%")

    if score == total:
        print("Excellent! Perfect score!")
    elif score >= total / 2:
        print("Great job! Keep learning!")
    else:
        print("Good try! Keep practicing!")


def play_game(name):

    score = 0
    random.shuffle(questions)

    print("\nWelcome to the General Knowledge Quiz,", name)
    print("Answer using A, B, or C.")

    for question in questions:
        print("\n" + question["question"])

        for option in question["options"]:
            print(option)

        answer = input("Your answer: ").upper()

        while answer not in ["A", "B", "C"]:
            print("Invalid answer! Try again.")
            answer = input("Your answer: ").upper()

        if check_answer(answer, question["answer"]):
            print("Correct!")
            score += 1
        else:
            print("Wrong answer!")
            print("Correct answer:", question["answer"])

    show_result(name, score, len(questions))


def main():
    name = input("\nEnter your name: ").upper()
    play_again = "yes"
    
    while play_again == "yes":
        play_game(name)

        play_again = input(
            "\nWould you like to play again? (yes/no): "
        ).lower()

        while play_again not in ["yes", "no"]:
            print("Please enter yes or no.")
            play_again = input("Play again? ").lower()

    print("\nThank you for playing!")


main()
