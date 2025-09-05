import random

print("Welcome to the Rock, Paper, Scissors game. Let's begin.")
get_number = int(input(' Choose "0" for Paper, "1" for Rock and "2" for Scissors:' ))
while get_number not in [0, 1,2 ]:
    get_number = int(input('Invalid input. Choose "0" for Paper, "1" for Rock and "2" for Scissors:'))
Attack = None
Defense = None

if get_number == 0:
    Attack = 0
    print("You chose Paper!")
elif get_number == 1:
    Attack = 1
    print("You chose Rock!")
elif get_number == 2:
    Attack = 2
    print("You chose scissors")

rock_paper_scissors = random.randint(0, 2)

if rock_paper_scissors == 0:
    Defense = 0
    print("I chose Paper")
elif rock_paper_scissors == 1:
    Defense = 1
    print("I chose Rock")
elif rock_paper_scissors == 2:
    Defense = 2
    print("I chose scissors")

if Attack == Defense:
    print("We drew! Let\'s try again!")
elif Attack > Defense:
    print("You won. Congratulation!")
else:
    print("I won. Better luck next time")
