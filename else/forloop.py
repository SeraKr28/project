fruits = ["Apple", "Banana", "Mango"]
for fruit in fruits:
    print(fruit)

student_score = [150, 202, 150, 523, 424, 943, 345, 123, 321]
total_exam_score = sum(student_score)
print(total_exam_score)

max = 0 # there is a module called max(). this is training
for number in student_score:
    if number > max:
        max = number
print(max)
    
for number in range(1, 10):
    print(number)


for number in range(1, 10, 3):
    print(number)

sum = 0
for math in range(1, 101):
    sum += math
print(sum)


for number in range(1,101):
    if number % 3 == 0 and number % 5 == 0:
        print("FizzBuzz")
    elif number % 3 == 0:
        print("Fizz")
    elif number % 5 == 0:
        print("Buzz")
    else:
        print(number)   

