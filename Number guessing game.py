import random

secretNum = random.randint(1, 50)
maxAtt = 5
attempt = 0

print("Number guessing game")

while attempt < maxAtt:
    guess = int(input("Guess the number (1 - 50): "))
    attempt += 1
    
    if guess == secretNum:
        print("You won! the number was " + str(secretNum) + "!")
        print("Attempts: ", attempt)
        break
    elif guess < secretNum:
        print("Higher!")
    else:
        print("Lower!")
        
    print("Attempts remaining: ", maxAtt - attempt)
else:
    print("You lost. The number was: ", secretNum)
