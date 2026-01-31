import random

while True:
    items = ["Rock", "Paper", "Scissor"]
    user_choice = int(input("What do you want to choose? (only 1, 2 or 3)\n1.Rock\n2.Paper\n3.Scissor\n"))
    bot_choice = random.choice(items)
    print(f"Your choice: {user_choice}, bot's choice: {bot_choice}")
    if user_choice == bot_choice:
        print("All choose the same! It's a tie!")
    elif user_choice == "1" and bot_choice == "Paper":
        print("Paper covered rock! You lose!")
    elif user_choice == "1" and bot_choice == "Scissor":
        print("Rock smashed scissor! You won!")
    elif user_choice == "2" and bot_choice == "Rock":
        print("Paper covered rock! you win!")
    elif user_choice == "2" and bot_choice == "Scissor":
        print("Scissor cuts paper! You lose!")
    elif user_choice == "3" and bot_choice == "Rock":
        print("Rock smashed scissor! You lose!")
    elif user_choice == "3" and bot_choice == "Paper":
        print("Scissor cuts paper! You win!")
    yn = input("Do you want to play the game?(y/n)")
    if yn != "y":
        break