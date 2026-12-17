import random
secret_number = random.randint(1,100)
guessed = False
while guessed == False:
    try:
        guess = int( input("write your guess here") )
        if guess == secret_number:
            print("You got it! Well done!")
            guessed = True
        elif guess > secret_number:
            print("Too high:)")
        elif guess < secret_number:
            print("Too low:)")
    except ValueError:
        print("Thats not a number! try again")