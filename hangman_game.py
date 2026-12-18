
import random

# WORD LIST
words = ["python", "computer", "science"]


# 1. CHOOSE A RANDOM WORD
def choose_word(word_list):
    return random.choice(word_list)


# 2. CHECK IF PLAYER WON
def check_win(display):
    return "_" not in display


# 3. UPDATE THE HIDDEN WORD
def update_display(secret_word, display, guess):
    new_display = ""

    for position, letter in enumerate(secret_word):
        if letter == guess:
            new_display += letter
        else:
            new_display += display[position]

    return new_display


# 4. CALCULATE SCORE
def calculate_score(score, won, level):
    if won:
        if level == "1":
            score += 10
        elif level == "2":
            score += 20
        elif level == "3":
            score += 30

    return score


# 5. SHOW LEADERBOARD
def show_leaderboard(leaderboard):
    print("\n🏆 LEADERBOARD")

    for name, points in leaderboard.items():
        print(name, ":", points)


# 6. PLAY ONE ROUND
def play_game():

    # Choose difficulty
    print("\nChoose difficulty:")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")

    level = input("Enter your choice: ")

    while level not in ["1", "2", "3"]:
        print("Invalid choice. Try again.")
        level = input("Enter your choice: ")

    if level == "1":
        attempts = 10
    elif level == "2":
        attempts = 6
    else:
        attempts = 4

    # Start round
    secret_word = choose_word(words)
    display = "_" * len(secret_word)
    guessed_letters = []
    won = False

    while attempts > 0:

        print("\nWord:", display)
        print("Attempts:", attempts)

        guess = input("Guess a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter one letter only!")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter!")
            continue

        guessed_letters.append(guess)

        if guess in secret_word:
            print("Correct guess!")

            display = update_display(
                secret_word, display, guess
            )

            if check_win(display):
                print("Congratulations! You won!")
                won = True
                break

        else:
            print("Wrong guess!")
            attempts -= 1

    if not won:
        print("\nGame over!")
        print("The word was:", secret_word)

    return won, level


# 7. MAIN PROGRAM
def main():

    show_welcome()

    player_name = input("Enter your name: ")

    score = 0
    leaderboard = {}
    leaderboard[player_name] = score

    play_again = "yes"

    while play_again == "yes":

        won, level = play_game()

        score = calculate_score(score, won, level)

        leaderboard[player_name] = score

        print("\nTotal score:", score)

        play_again = input(
            "Play again? (yes/no): "
        ).lower()

    show_leaderboard(leaderboard)

    show_goodbye(player_name)


# 8. WELCOME AND GOODBYE
def show_welcome():
    print("======================")
    print("  WELCOME TO HANGMAN")
    print("======================")


def show_goodbye(name):
    print("\nThank you for playing,", name)


# START THE PROGRAM
if __name__ == "__main__":
    main()
