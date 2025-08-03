import random

playing=True
n=str(random.randint(0,10))

print("I will henerate a number from 0 to 9, and you have to guess thje number one digit at a time.")

print ("The game ends when you get 1 hero!")

while playing:
    guess = input("Give me your best guess!\n")
    if n == guess:
        print ("you won")
        print("The number was ",n)
        break

    else:
        print("wrong. try again \n")