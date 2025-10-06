import random

def main():
    print("Let's play the guessing game")

    cg = random.randint(1, 100)
    yg = 0
    guesses = 1
    while(yg != cg):
        yg = int(input("Enter a no. between 0 to 100: "))
        if(yg<100 and yg>0):
            if(yg > cg):
                print("Enter a lower value")
                guesses +=1
            elif(yg < cg):
                print("Enter a higher value")
                guesses +=1
        else:
            print("Please enter a valid choice")

    print(f"It took you {guesses} guesses to guess the no.{cg} correctly")

main()
        

    
    

    

