import random

top_of_range = int(input("Type a number : "))

if top_of_range < 0:
    print("Please type a num greater then 0 ")
    quit()
else:
    print("Please type your guessing number.")


random_move =  random.randrange(0 ,top_of_range)
your_move = input("enter digit:")

print(f"Your move is {your_move} and computer move is {random_move}")

if your_move == random_move:
    print("Wow you guess correct!")
else:
    print("Ooh you guess wrong!")