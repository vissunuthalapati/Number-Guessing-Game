import random
def number_guessing_game():
    best_score = None
    while True:
        print("\n--- Number Guessing Game ---")
        number = random.randint(1, 100)
        attempts = 0

        print("I have chosen a number between 1 and 100. Try to guess it!")

        while True:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < number:
                print("Too low!")
            elif guess > number:
                print("Too high!")
            else:
                print(f"Correct! You guessed it in {attempts} attempts.")
                if best_score is None or attempts < best_score:
                    best_score = attempts
                    print("New best score!")
                print(f"Best score so far: {best_score} attempts.")
                break

        play_again = input("\nDo you want to play again? (yes/no): ").lower()
        if play_again != "yes":
            print("Thanks for playing!")
            print(f"Your best score was: {best_score} attempts.")
            break

number_guessing_game()
import random

def number_guessing_game():
    best_score = None

    while True:
        print("\n--- Number Guessing Game ---")
        print("Select difficulty level:")
        print("1. Easy (1-10)")
        print("2. Medium (1-50)")
        print("3. Hard (1-100)")

        choice = input("Enter your choice (1/2/3): ")

        if choice == "1":
            max_num = 10
        elif choice == "2":
            max_num = 50
        elif choice == "3":
            max_num = 100
        else:
            print("Invalid choice. Defaulting to Easy level.")
            max_num = 10

        number = random.randint(1, max_num)
        attempts = 0

        print(f"\nI have chosen a number between 1 and {max_num}. Try to guess it!")

        while True:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < number:
                print("Too low!")
            elif guess > number:
                print("Too high!")
            else:
                print(f"Correct! You guessed it in {attempts} attempts.")
                if best_score is None or attempts < best_score:
                    best_score = attempts
                    print("New best score!")
                print(f"Best score so far: {best_score} attempts.")
                break

        play_again = input("\nDo you want to play again? (yes/no): ").lower()
        if play_again != "yes":
            print("Thanks for playing!")
            print(f"Your best score was: {best_score} attempts.")
            break
number_guessing_game()
