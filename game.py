from unittest import result


def get_guess():
    while True:
        text = input("Guess a number: ")
        try:
            guess = int(text)
        except ValueError:
            print("Please enter a whole number")
            continue
        if guess < 1 or guess > 100:
            print("Please enter a number between 1 and 100")
            continue
        return guess


def check_guess(guess, secret):
        if guess == secret:
            return "Correct"
        elif guess < secret:
            return "Too low"
        else:
            return "Too high"

def play_human(secret):
    guesses = 0
    while True:
        guess = get_guess()
        guesses += 1
        result = check_guess(guess, secret)
        print(result)
        if result == "Correct":
            break
    return guesses
