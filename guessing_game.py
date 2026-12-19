"""
Number Guessing Game
A beginner Python project.
The computer picks a random number and you try to guess it.
"""

import random


def play():
    secret = random.randint(1, 100)
    attempts = 0
    max_attempts = 7

    print("=== Number Guessing Game ===")
    print(f"I am thinking of a number between 1 and 100. You have {max_attempts} tries.")

    while attempts < max_attempts:
        try:
            guess = int(input("Enter your guess: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        attempts += 1

        if guess < secret:
            print("Too low!")
        elif guess > secret:
            print("Too high!")
        else:
            print(f"Correct! You guessed it in {attempts} attempt(s).")
            return

        print(f"Attempts left: {max_attempts - attempts}")

    print(f"Game over! The number was {secret}.")


def main():
    while True:
        play()
        again = input("Play again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
