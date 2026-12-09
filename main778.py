import random
secret_number = random.randint(1, 100)
while True:
    guess = int(input("Guess the number: "))
    if guess < secret_number:
        print("My number is more")
    elif guess > secret_number:
        print("My number is less")
    else:
        print("Congratulations! Number guessed!")
        break