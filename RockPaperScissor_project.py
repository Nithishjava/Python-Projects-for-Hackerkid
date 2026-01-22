import random

def rockPaperScissor(user_choice):
    choices = ['r','p','s']
    computer_choice = random.choice(choices)
    if user_choice == computer_choice:
        return 0.5
    elif user_choice == 'r':
        if computer_choice=='s':
            return 1
        elif computer_choice=='p':
            return 0
    elif user_choice == 'p':
        if computer_choice=='r':
            return 1
        elif computer_choice=='s':
            return 0
    elif user_choice == 's':
        if computer_choice=='p':
            return 1
        elif computer_choice=='r':
            return 0
        
def user_input():
    user_choice = input("Enter your choice (rock -> r, paper -> p, scissors -> s): ").lower()
    while user_choice not in "rps":
        user_choice = input("Invalid input. Please enter rock (r), paper (p), or scissors (s): ").lower()
    return user_choice

def game():
    user_score=0
    computer_score=0
    rounds = 5
    for i in range(rounds):
        print("Round", i+1)
        user_choice = user_input()

        scores = rockPaperScissor(user_choice)

        user_score+=scores
        computer_score+=1-scores
        
        if scores == 1:
            print("You win this round!")
        elif scores==0:
            print("Computer wins this round!")
        else:
            print("Its a tie this round!")