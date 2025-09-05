print("Let's check if you provided me with an even number")
number = int(input("Type a whole number: "))

if number % 2 == 0:
    print("The number is even")
else:
    print("The number is odd")

a = 10
b = 20
c = int(input("Write a whole number: "))

if a and b > c:
    print("Thats nice")
else:
    print("Not very nice")
if b > a or b == a:
    print("Okay")
else:
    print("Not okay")
