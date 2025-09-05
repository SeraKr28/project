#name = input("Enter your name: ")
#lenght_of_name = len(name)
#print("Number of letters in your name: " + str(lenght_of_name))
#print(5**6)
#print(7//2)
#print(3 * (3 + 3) / 3 - 3)
my_height = float(input("What is your height in meters? "))
my_weight = float(input("What is your weight in kg? "))
bmi = my_weight / my_height ** 2
is_overweight = None
if bmi >= 25:
        is_overweight= True
else: is_overweight = False


#print(bmi)
#print(int(bmi))
#print(f"{bmi:.2f}")
#print(round(bmi, 2)) # easier then the f"{bmi:.2f}"

print(f"You are {my_weight} kg, at a height of {my_height}. So, on the statement that you are overweight: It's {is_overweight}: {round(bmi, 2)} BMI")


print(10 % 3) # equals 1 because 3 is 3 times in 10 and leaves 1 which is the answer of 10 % 3