# Function to perform the calculation
def calculate(num1, num2, operation):
    if operation == '+':
        return num1 + num2
    elif operation == '-':
        return num1 - num2
    elif operation == '*':
        return num1 * num2
    elif operation == '/':
        # Handle division by zero
        if num2 == 0:
            return "Error: Division by zero is not allowed."
        return num1 / num2
    else:
        return "Error: Invalid operation."

# Get user input
try:
    num1 = float(input("Enter the first number: "))
    operation = input("Enter an operation (+, -, *, /): ")
    num2 = float(input("Enter the second number: "))

    # Perform the calculation and print the result
    result = calculate(num1, num2, operation)
    print(f"{num1} {operation} {num2} = {result}")

except ValueError:
    print("Invalid input. Please enter valid numbers.")