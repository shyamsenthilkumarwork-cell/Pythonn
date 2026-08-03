def add(x,y):
    return x +y;

def divide(x,y):
    try:
        result = x / y
        return result
    except ZeroDivisionError:
        return "Error: Division by zero is not allowed."

def sub(x,y):
    return x-y;

def multiply(x,y):
    return x*y;

def power(x,y):
    return x**y;

def mod(x,y):
    try:
        result = x%y
        return result
    except ZeroDivisionError:
        return "Error: Division by zero is not allowed."

def floor_division(x,y):
    try:
        result= x//y
        return result
    except ZeroDivisionError:
        return "Error: Division by zero is not allowed."

def square_root(x):
    if x<0:
        return "Error: Square root of negative number is not defined."
    else:
        return x**0.5;

def cube_root(x):
    if x<0:
        return -(-x)**(1/3)
    else:
        return x**(1/3);

def factorial(x):
    if x<0:
        return "Error: Factorial of negative number is not defined."
    elif x==0 or x==1:
        return 1
    else:
        return x*factorial(x-1);

while True:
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

    operation= int(input("Enter an operation number: "))

    


    match operation:
        case 1:
            x=float(input("Enter first number: "))
            y=float(input("Enter second number: "))
            print("Result:", add(x,y))
        case 2:
            x=float(input("Enter first number: "))
            y=float(input("Enter second number: "))
            print("Result:", sub(x,y))
        case 3:
            x=float(input("Enter first number: "))
            y=float(input("Enter second number: "))
            print("Result:", multiply(x,y))
        case 4:
            x=float(input("Enter first number: "))
            y=float(input("Enter second number: "))
            print("Result:", divide(x,y))
        case 5:
            x=float(input("Enter first number: "))
            y=float(input("Enter second number: "))
            print("Result:", power(x,y))
        case 6:
            x=float(input("Enter first number: "))
            y=float(input("Enter second number: "))
            print("Result:", mod(x,y))
        case 7:
            x=float(input("Enter first number: "))
            y=float(input("Enter second number: "))
            print("Result:", floor_division(x,y))
        case 8:
            x=float(input("Enter first number: "))
            print("Result:", square_root(x))
        case 9:
            x=float(input("Enter first number: "))
            print("Result:", cube_root(x))
        case 10:
            x=float(input("Enter first number: "))
            print("Result:", factorial(x))
        case 11:
            break
        case _:
            print("Invalid operation number.")