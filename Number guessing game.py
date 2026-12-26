import random
secretNum = random.randint(1,50)

print("Number guessing game")

guess = int(input("Guess the number (1 - 50): "))

while guess <= 50:
  attempt = 1
  if guess = secretNum:
    print("You won! the number was" + secretNum + "!")

    
