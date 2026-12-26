import random

def main():
    secret = random.randint(1, 100)
    guess = int(input("Guess a number :"))

    if guess == secret:
        print("Correct")
    elif guess < secret:
        print("Too low")
    else:
        print("Too high")



if __name__ == "__main__":
    main()