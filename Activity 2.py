import random

while True:
    user=input("Enter a choice (rock,paper,scissors)")
    computer=random.choice(["rock","paper","scissors"])
    print (f"\nyou chose {user}, computer chose {computer}.\n")

    if user == computer:
        print ("Tie!")
    elif user == "rock":
        if computer == "paper":
            print("you lose")
        else:
            print("you win")
    elif user == "paper":
        if computer == "scissors":
            print("you lose")
        else:
            print("you win")
    elif user == "scissors":
        if computer == "rock":
            print("you lose")
        else:
            print("you win")

    play=input("play again? y/n")
    if play == "n":
        break