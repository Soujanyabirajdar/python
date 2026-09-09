import random

def number_guessing_game():
    print("welcome to the number guessing game!")
    print("I'am thinking of a number between 1 and 100.")

    number=random.randint(1,100)
    attempts=0
    while True:
        guess=int(input("Guess a number:"))
        attempts+=1
        if guess<number:
            print("too low!, try again.")
        elif guess>number:
            print("too high!, try again.")
        else:
            print(f"congratulations! you guessed the number {number} in {attempts} attempts.")

if __name__=="__main__":
    number_guessing_game()
