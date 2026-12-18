
import random


# 1. CHOOSE DIFFICULTY
def choose_difficulty():
    print("\nChoose difficulty:")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")

    level = input("Enter your choice: ")

    while level not in ["1", "2", "3"]:
        print("Invalid choice! Try again.")
        level = input("Enter your choice: ")

    if level == "1":
        attempts = 10
    elif level == "2":
        attempts = 5
    else:
        attempts = 3

    return level, attempts


# 2. PLAY ONE ROUND
def play_game():

    secret_number = random.randint(1, 100)

    level, attempts = choose_difficulty()

    won = False

    print("\nGuess a number between 1 and 100!")

    while attempts > 0:

        try:
            guess = int(input("Your guess: "))
        except ValueError:
            print("Please enter a valid whole number!")
            continue

        if guess < 1 or guess > 100:
            print("Choose a number between 1 and 100!")
            continue

        if guess == secret_number:
            print("Congratulations! You won!")
            won = True
            break

        elif guess > secret_number:
            print("Too high!")

        else:
            print("Too low!")

        attempts -= 1
        print("Attempts remaining:", attempts)

    if not won:
        print("\nGame over!")
        print("The secret number was:", secret_number)

    return won, level


# 3. CALCULATE SCORE
def calculate_score(score, won, level):

    if won:
        if level == "1":
            score += 10
        elif level == "2":
            score += 20
        else:
            score += 30

    return score


# 4. MAIN PROGRAM
def main():

    print("==============================")
    print("  NUMBER GUESSING GAME")
    print("==============================")

    player_name = input("Enter your name: ")

    score = 0
    play_again = "yes"

    while play_again == "yes":

        won, level = play_game()

        score = calculate_score(score, won, level)

        print("\nYour total score:", score)

        play_again = input(
            "Play again? (yes/no): "
        ).lower()

    print("\nThank you for playing,", player_name)
    print("Final score:", score)


# START PROGRAM
if __name__ == "__main__":
    main()
