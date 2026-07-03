def calculate (num1, num2, operation):
    """
    Perform a mathematical operation based on the user's choice.
    """
    
    if operation == "+":
        return num1 + num2
    
    elif operation == "-":
        return num1 - num2
    
    elif operation == "*":
        return num1 * num2
    
    elif operation == "/":
        if num2 == 0:
            return "Error: Division by zero is not allowed."
        return num1 / num2
    
    else:
        return "Invalid operation."
    
def main():
    print("=" * 35)
    print("      SIMPLE CALCULATOR")
    print("=" * 35)
    
    while True:
        try:
            num1 = float(input("\nEnter the first number: "))
            num2 = float(input("Enter the second number: "))

            operation = input("Choose an operation (+, -, *, /): ")

            result = calculate(num1, num2, operation)

            print(f"\nResult: {result}")

        except ValueError:
            print("Error: Please enter valid numbers.")

        again = input("\nDo you want to perform another calculation? (y/n): ").lower()

        if again != "y":
            print("\nThank you for using Simple Calculator!")
            break


if __name__ == "__main__":
    main()
    