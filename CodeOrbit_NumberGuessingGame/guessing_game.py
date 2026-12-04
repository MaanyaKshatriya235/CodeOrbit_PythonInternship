"""CodeOrbit Tech - Task 3: Number Guessing Game"""

import random

LOW, HIGH = 1, 100


def play_round():
    """Play one round and return the number of attempts taken."""
    secret = random.randint(LOW, HIGH)
    attempts = 0
    print(f"\nI'm thinking of a number between {LOW} and {HIGH}.")

    while True:
        try:
            guess = int(input("Your guess: "))
        except ValueError:
            print("Please enter a valid whole number.")
            continue  # invalid input doesn't count as an attempt

        attempts += 1

        if guess < secret:
            print("Too low! Try again.")
        elif guess > secret:
            print("Too high! Try again.")
        else:
            print(f"Correct! You guessed it in {attempts} attempt(s).")
            return attempts


def main():
    print("===== NUMBER GUESSING GAME =====")
    rounds = 0
    best = None

    while True:
        attempts = play_round()
        rounds += 1
        if best is None or attempts < best:
            best = attempts

        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            break

    print(f"\nRounds played: {rounds} | Best score: {best} attempt(s)")
    print("Thanks for playing!")


if __name__ == "__main__":
    main()
