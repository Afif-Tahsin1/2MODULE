#Importing random modules
import random
playing = True
number = random.randint(10, 20)
print('I will generate a number from 0 to 10 and you have to guess the number one digit at a time.')
print('The game will end when you get 1 hero!')
while playing:
    try:
        guess = int(input("Give me your best guess! \n"))
        if number == guess:
            print("You won the game!")
            print(f"The number was {number}")
            break
        else:
            print("Your guess is not quite right. Try again \n")
    except ValueError:
        print("You can write only number!")
    except Exception as e:
        print(f"An error occured! {e}")
    
    