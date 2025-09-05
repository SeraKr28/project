print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))
bill = 0

if height > 120:
    print("You can ride the rollercoaster")
    age = int(input("How old are you? "))
    if age < 12:
        print("Your ticket costs 5€")
        bill = 5
    elif age <= 18:
        print("Your ticket costs 7€")
        bill = 7
    elif age >= 45 and age <= 55:
        print("Your tickets are for free")
    else:
        print("Your ticket costs 12€")
        bill = 12
    
    wants_a_pic = input("Do you want a picture? Type y for YES and n for NO")
    if wants_a_pic == 'y':
        bill += 3
        print(f"Your total bill is: {bill}")
    elif wants_a_pic == 'n':
        print(f"Your total bill is: {bill}")
    else:
        print("Not a valid answer. Please start from the beginning!")

elif height == 120:
    print("Ask your Mom!")
else:
    print("You can't ride the rollercoaster")