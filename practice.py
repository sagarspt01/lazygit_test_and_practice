import random


def guessgame():
    num = random.randint(1, 100)
    attempts = 0

    while True:
        guess = int(input("ENter number"))
        attempts += 1
        if guess > num:
            print("Too Large")
        elif guess < num:
            print("Too small")
        elif guess == num:
            print("COrrect ans")
            return attempts


result = guessgame()
print(result)
print("This is from main branch")
