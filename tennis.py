import random as rd


def intro():
    print("Welcome to this game Let's toss the coin!")
    print("Tossing...")
    TossNumber = rd.randint(0,1)
    if TossNumber == 0 :
        print("P1 wins the tossing!")
        Choice = input("Please Would you like to serve first or receive first? (S/R)")

        if Choice == "S":
            print("P1 chose to serve!")
            print("Taking the photo!")
            print("Warm-up on court...")
        
    else:
        print("P2 wins the tossing!")
        Choice = input("Please Would you like to serve first or receive first? (S/R)")

        if Choice == "S":
            print("P2 chose to serve!")
            print("Taking the photo!")
            print("Warm-up on court...")

intro()        

