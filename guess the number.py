import random

number=random.randint(1,10)
c=0
while True:
    c+=1
    n=int(input("Enter (1-10):"))
    if number == n:
        print(f"You Guess the number is : {c}th attempt")
        print("You Won 🏆")
        break
    else:
        print("Try again ❌")
        