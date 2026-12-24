import random

rand_num = random.randint(1, 100)


live = 5

while True:
    num = int(input("\nGuess the number between 1 and 100: "))
    if num == rand_num:
        print("Congratulations! You guessed the number.")
        break
    elif num < rand_num:
        live -= 1
        print("You guessed too low!")
    elif num > rand_num:
        live -= 1
        print("You guessed too high!")

    if live == 0:
        print("You lose. Game over.")
        break

    print("You have", live, "lives left.")
