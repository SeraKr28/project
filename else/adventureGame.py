print("Welcome to Treasure Island. \nYour mission is to find the treasure")
print("You are at a cross road. Where do you want to go?")
direction = input("Type left or right: ")
if direction.lower() == 'left':
    print("You have come to a lake. There is an island in the middle of the lake.")
    wait_or_swim = input("Type wait to wait for a boat. Type swim to swim across ")
    if wait_or_swim.lower() == 'wait':
        print("Some kind pirates have agreed to take you to the island.")
        print("There are now 3 doors infront of you.")
        color_door = input("Choose between the Blue, Red or Yellow door. ")

        if color_door.lower() == 'blue':
            print("The room is freazing cold. Game Over")
        elif color_door.lower() == 'red':
            print("The room is full of fire. Game Over")
        elif color_door.lower() == 'yellow':
            print("You found the hidden treasure.")
            print("Congratulations. You won!")
        else:
            print("Incorrect input. Please start from the beginning")

    elif wait_or_swim.lower() == 'swim':
        print(" You have been attacked by sharks. Game Over")
    else:
        print("Incorrect input. Please start from the beginning")

elif direction.lower() == 'right':
    print("You have been attacked by pirates. Game Over")
else:
    print("Incorrect input. Please start from the beginning")