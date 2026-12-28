import random

from game import play_human


def main():
    secret = random.randint(1, 100)
    guesses = play_human(secret)
    print(f"You got it in {guesses} guesses!")
if __name__ == "__main__":
    main()