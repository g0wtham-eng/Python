import random#import is uses to access the inbuilt functions in the python.import is a key to acess the functions.
inputs=["rock","paper","scissors"]#It uses to print the computer choice.
while True:#It will used to run the code infinite no times.
    your_choice=int(input("enter your choice: type 0 for rock, 1 for paper, 2 for scissors,3 for quit:"))
    if your_choice>=4 or your_choice<0:#If user enters greater than 4 it will stop
        print("You entered the wrong option ,you lose")
    else:
        computer_choice=random.randint(0,2)#It will select the random numbers from the range of 0-2
        if your_choice==3:
            print("Thanks for playing")
            break
        elif computer_choice == your_choice:
            print("computer chose:",inputs[computer_choice])
            print("it's draw chocolate pinch.")
        elif computer_choice == 0 and your_choice == 2:
            print("computer chose:",inputs[computer_choice])
            print("you lose ayyeyyo.")
        elif your_choice == 0 and computer_choice == 2:
            print("computer chose:",inputs[computer_choice])
            print("you win hurray.")
        elif computer_choice > your_choice:
            print("computer chose:",inputs[computer_choice])
            print("you lose ayyeyyo.")
        elif your_choice > computer_choice:
            print("computer chose:",inputs[computer_choice])
            print("you win hurray.")
