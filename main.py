import random

def main():
    secret = random.randint(1, 100)
    guesses = 0
    while True:
        guess = int(input("Guess a number: "))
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