import random


a=random.randint(1,100)

while (True):
    num=int(input("Guess the number from 1 to 100: "))

    if num>a:
        print("Number is too High")
    elif num<a:
        print("Number is too Low")
    else:
        print(f"Your guessed {num} is correct")
        break        



