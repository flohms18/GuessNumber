import random as rd

def GuessNumber():

    GuessedNumber = rd.randint(0,100)

    while True:
        SelectedNumber = int(input("Pick a Number! -> "))

        if GuessedNumber > SelectedNumber:
            print("Too Low!")
            
        elif GuessedNumber < SelectedNumber:
            print("Too High")
            
        else:
            print("Congrats!")
            break


GuessNumber()



