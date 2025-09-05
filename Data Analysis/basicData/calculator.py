while True:
    try:    
        x = int(input('Enter a number: '))
        break
    except ValueError:
        print('Invalid input. Please enter a valid integer.')
while True:
    try:
        y = int(input('Enter another number: '))
        break   
    except ValueError:
        print('Invalid input. Please enter valid integers.')
    

while True:
    operation = input('Enter an operation (+, -, *, /): ')
    try:
        if operation == '+':
            result = x + y
        elif operation == '-':
            result = x - y
        elif operation == '*':
            result = x * y
        elif operation == '/':
            while y == 0:
                print('Error: Division by zero')
                y = int(input('Enter another number (not zero): '))
            result = x / y
        else:
            print('Error: Invalid operation')
            continue  # ask again
        break  # valid → break out of loop
    except Exception as e:
        print(f'An error occurred: {str(e)}')


print(f'The result of {x} {operation} {y} is: {result}')