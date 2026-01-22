import random

list1 = []

user_inputs = input("Enter a number between 1 and 100 inclusive: ")
while int(user_inputs)<1 or int(user_inputs)>100:
    user_inputs = input("Invalid input. Please enter a number between 1 and 100 inclusive: ")
    hello = False
    while not hello:
        try:
            user_inputs = int(user_inputs)
            hello = True
        except Exception as e:
            print("Invalid input. Please enter a valid integer. Error:", e)
            user_inputs = input("Enter a number between 1 and 100 inclusive: ")
            hello = False

danger_num = random.randint(1,100)

while user_inputs != danger_num:
    print("You misseed the number! You can continue.")
    list1.append(user_inputs)
    user_inputs = input("Enter a number between 1 and 100 inclusive: ")
    hello = False
    while not hello:
        try:
            user_inputs = int(user_inputs)
            hello = True
        except Exception as e:
            print("Invalid input. Please enter a valid integer. Error:", e)
            user_inputs = input("Enter a number between 1 and 100 inclusive: ")
            hello = False

    while user_inputs<1 or user_inputs>100:
        user_inputs = input("Invalid input. Enter a valid input between 1 and 100 inclusive: ")

print("You guessed the danger number, you lost... The numbers you entered were:", list1)