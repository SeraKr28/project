bill = 0

print("Welcome to our Pizza app!")
size = input(" What size Pizza do you want? S, M or L? ")
peperoni = input("Do you want peperoni on your pizza? y or n? ")
extra_cheese = input("Do you want extra cheese on your pizza? y or n? ")

if size.lower() == 's':
    bill += 15
    if peperoni == 'y':
        bill += 2
elif size.lower() == 'm':
    bill += 20
    if peperoni == 'y':
        bill += 3
elif size.lower() == 'l':
    bill += 25
    if peperoni == 'y':
        bill += 3
else:
    print("That is not a valid input")
    exit()
    
if extra_cheese == 'y':
    bill += 1

print(f"Your total bill is: {bill}€")