import random as rd

def guess_number():
    random_number = rd.randint(0, 100)
    
    print("🎯 Welcome to the Guessing Game! Pick a number between 0 and 100.")
    
    while True:
        
        my_number = int(input("Your guess: "))

        if my_number > random_number:
            print("📉 Too high! Try again.")
        elif my_number < random_number:
            print("📈 Too low! Try again.")
        else:
            print(f"✅ Congrats! You guessed it in {attempts} attempts 🎉")
            break

guess_number()

