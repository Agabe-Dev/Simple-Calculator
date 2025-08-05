def calculate(num1, num2, operation):
    if operation == '+':
        return num1 + num2
    elif operation == '-':
        return num1 - num2
    elif operation == '*':
        return num1 * num2
    elif operation == '/':
        if num2 == 0:
            return "Error: Division by zero is not allowed."
        return num1 / num2
    else:
        return "Error: Invalid operation. Please use +, -, *, or /."

def main():
    try:
        # Ask the user to input two numbers
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))

        # Ask the user to input a mathematical operation
        operation = input("Enter the operation (+, -, *, /): ")

        # Perform the operation and print the result
        result = calculate(num1, num2, operation)
        print(f"{num1} {operation} {num2} = {result}")

    except ValueError:
        print("Error: Please enter valid numbers.")

if __name__ == "__main__":
    main()
