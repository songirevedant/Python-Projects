import random

def your_choice():
    choice = input("Enter rock, paper or scissors: ").lower()
    while choice not in ["rock", "paper", "scissors"]:
        print("Invalid choice, Try Again.")
    print("You choose ",choice)
    return choice

def comp_choice():
    a = random.choice(["rock", "paper", "scissors"])
    print("Computer choose ",a)
    return a

 
def main():
    yc = your_choice()
    cc = comp_choice()

    if(yc == cc):
        print("It's a TIE!!")

    elif((yc == "rock" and cc == "scissors") or (yc == "scissors" and cc == "paper") or (yc == "paper" and cc == "rock")):
        print("Hurray!!! , You WON")

    else:
        print("Alas, You LOST")

main()
    