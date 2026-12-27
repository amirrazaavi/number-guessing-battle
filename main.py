import random

def main():
    secret = random.randint(1, 100)
    guesses = 0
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
        guesses += 1
        if guess == secret:
            print("Correct")
            print(f"You got it in {guesses} guesses!")
            break
        elif guess < secret:
            print("Too low")
        else:
            print("Too high")


if __name__ == "__main__":
    main()