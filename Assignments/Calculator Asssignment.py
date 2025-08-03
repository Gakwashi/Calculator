# Simple Calculator Program
print("Simple Calculator")
print("Operations available: + (addition), - (subtraction), * (multiplication), / (division)")

# Get user input
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
operation = input("Enter operation (+, -, *, /): ")

# Perform calculation
result = 0
if operation == '+':
    result = num1 + num2
elif operation == '-':
    result = num1 - num2
elif operation == '*':
    result = num1 * num2
elif operation == '/':
    if num2 != 0:  # Check for division by zero
        result = num1 / num2
    else:
        print("Error: Cannot divide by zero!")
        exit()
else:
    print("Invalid operation entered!")
    exit()

# Display result
print(f"\nResult: {num1} {operation} {num2} = {result}")