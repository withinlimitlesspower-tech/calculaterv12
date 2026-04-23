import sys

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Division by zero"
    return a / b

def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")

def get_operation():
    print("\nSelect operation:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")
    while True:
        choice = input("Enter choice (1/2/3/4/5): ")
        if choice in ['1', '2', '3', '4', '5']:
            return choice
        print("Invalid choice. Please enter 1, 2, 3, 4, or 5.")

def main():
    print("Welcome to the Simple Calculator!")
    while True:
        operation = get_operation()
        if operation == '5':
            print("Goodbye!")
            sys.exit(0)
        num1 = get_number("Enter first number: ")
        num2 = get_number("Enter second number: ")
        if operation == '1':
            result = add(num1, num2)
            print(f"{num1} + {num2} = {result}")
        elif operation == '2':
            result = subtract(num1, num2)
            print(f"{num1} - {num2} = {result}")
        elif operation == '3':
            result = multiply(num1, num2)
            print(f"{num1} * {num2} = {result}")
        elif operation == '4':
            result = divide(num1, num2)
            print(f"{num1} / {num2} = {result}")

if __name__ == "__main__":
    main()
