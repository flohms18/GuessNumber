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
            return True
        elif Choice == "R":
            print("P1 chose to receive!")
            print("Taking the photo!")
            print("Warm-up on court...")
            return False
        else :
            while Choice != "S" or Choice != "R" :
                print("Please select a proper value")
                break
        
    else:
        print("P2 wins the tossing!")
        Choice = input("Please Would you like to serve first or receive first? (S/R)")

        if Choice == "S":
            print("P2 chose to serve!")
            print("Taking the photo!")
            print("Warm-up on court...")
            return False
        elif Choice == "R":
            print("P1 chose to receive!")
            print("Taking the photo!")
            print("Warm-up on court...")
            return True
        else :
            while Choice != "S" or Choice != "R" :
                print("Please select a proper value")
                break

def Start():
    if intro() == True:
        print("P1 to serve")
    else:
        print("P2 to serve")


Start()



def Match():
    Board = ["0", "15", "30", "40", "A"]
    
    ScoreP1 = 0
    ScoreP2 = 0

    while True:
        Point = rd.randint(0, 1)
        if Point == 0:
            ScoreP1 += 1
        else:
            ScoreP2 += 1

        # Handle game-winning conditions
        if ScoreP1 >= 4 or ScoreP2 >= 4:
            if abs(ScoreP1 - ScoreP2) >= 2:
                winner = "Player 1" if ScoreP1 > ScoreP2 else "Player 2"
                print(f"{winner} wins the game!")
                break
        
        # Print current score in tennis format
        if ScoreP1 >= 3 and ScoreP2 >= 3:
            if ScoreP1 == ScoreP2:
                print("Deuce")
            elif ScoreP1 > ScoreP2:
                print("Advantage Player 1")
            else:
                print("Advantage Player 2")
        else:
            print(f"{Board[min(ScoreP1, 3)]} - {Board[min(ScoreP2, 3)]}")




Match()
        
        





