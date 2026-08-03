# Function to perform addition
def add(x, y):
    return x + y

# Function to perform division with zero division handling
def divide(x, y):
    try:
        result = x / y
        return result
    except ZeroDivisionError:
        return "Error: Division by zero is not allowed."

# Function to perform subtraction
def sub(x, y):
    return x - y

# Function to perform multiplication
def multiply(x, y):
    return x * y

# Function to calculate power (x raised to y)
def power(x, y):
    return x ** y

# Function to calculate modulus with zero division handling
def mod(x, y):
    try:
        result = x % y
        return result
    except ZeroDivisionError:
        return "Error: Division by zero is not allowed."

# Function to perform floor division with zero division handling
def floor_division(x, y):
    try:
        result = x // y
        return result
    except ZeroDivisionError:
        return "Error: Division by zero is not allowed."

# Function to calculate square root
def square_root(x):
    if x < 0:
        return "Error: Square root of negative number is not defined."
    else:
        return x ** 0.5

# Function to calculate cube root
def cube_root(x):
    if x < 0:
        return -(-x) ** (1 / 3)
    else:
        return x ** (1 / 3)

# Recursive function to calculate factorial
def factorial(x):
    if x < 0:
        return "Error: Factorial of negative number is not defined."
    elif x == 0 or x == 1:
        return 1
    else:
        return x * factorial(x - 1)

# Main program loop
while True:

    # Display calculator menu
    print("Select Operation:")
    print("1. Addition(+)")
    print("2. Subtraction(-)")
    print("3. Multiplication(*)")
    print("4. Division(/)")
    print("5. Power(**)")
    print("6. Modulus(%)")
    print("7. Floor Division(//)")
    print("8. Square Root()")
    print("9. Cube Root()")
    print("10. Factorial()")
    print("11. Exit")

    # Get user's choice
    operation = int(input("Enter an operation number: "))

    # Execute the selected operation
    match operation:

        # Addition
        case 1:
            x = float(input("Enter first number: "))
            y = float(input("Enter second number: "))
            print("Result:", add(x, y))

        # Subtraction
        case 2:
            x = float(input("Enter first number: "))
            y = float(input("Enter second number: "))
            print("Result:", sub(x, y))

        # Multiplication
        case 3:
            x = float(input("Enter first number: "))
            y = float(input("Enter second number: "))
            print("Result:", multiply(x, y))

        # Division
        case 4:
            x = float(input("Enter first number: "))
            y = float(input("Enter second number: "))
            print("Result:", divide(x, y))

        # Power
        case 5:
            x = float(input("Enter first number: "))
            y = float(input("Enter second number: "))
            print("Result:", power(x, y))

        # Modulus
        case 6:
            x = float(input("Enter first number: "))
            y = float(input("Enter second number: "))
            print("Result:", mod(x, y))

        # Floor Division
        case 7:
            x = float(input("Enter first number: "))
            y = float(input("Enter second number: "))
            print("Result:", floor_division(x, y))

        # Square Root
        case 8:
            x = float(input("Enter first number: "))
            print("Result:", square_root(x))

        # Cube Root
        case 9:
            x = float(input("Enter first number: "))
            print("Result:", cube_root(x))

        # Factorial
        case 10:
            x = float(input("Enter first number: "))
            print("Result:", factorial(x))

        # Exit the program
        case 11:
            break

        # Handle invalid menu choice
        case _:
            print("Invalid operation number.")
