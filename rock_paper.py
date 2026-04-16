import random #loads pythons built in random module#
print("Welcome to the Rock, Paper, Scissor Game")
print("==========================================")
name=input("enter your name:") #allows user to enter their name
computerName=input("enter computers name:")
user_choice=int(input("enter your choice, scissor (0),Rock(1),Paper(2:)"))
computer_choice=random.randint(0,2) #allows computer to pick and player to pick
if computer_choice==0:
    computer_name="scissor"
elif computer_choice==1:            #code allows computer to choose
    computer_name="rock"
else:
    computer_name="paper"

if user_choice==0:
    user_name="scissor"
elif user_choice==1:            #code allows computer to choose
    user_name="rock"
else:
    user_name="paper"
#decision structure to determine winner of the game
print(f'{computerName} {computer_name}, {name} {user_name}')
if computer_choice==user_choice:
    print ("It is a draw")
elif (computer_choice==0 and user_choice==2) or (computer_choice==1 and user_choice==0) or (computer_choice==2 and user_choice==1):
    print(f"{computerName} wins")
else:
    print(f"{name} wins")
