"""A simple calculator module."""


def calculator() -> None:
    """Perform basic arithmetic operations (+, -, *, /) between two numbers."""
    try:
        no_1: float = float(input("Enter your first number: "))
        operation: str = input("Enter arithmetic operation (+, -, *, /): ").strip()
        no_2: float = float(input("Enter your second number: "))

        if operation == "+":
            print(f"The sum of {no_1} + {no_2} is {no_1 + no_2}")
        elif operation == "-":
            print(f"The difference of {no_1} - {no_2} is {no_1 - no_2}")
        elif operation == "*":
            print(f"The product of {no_1} * {no_2} is {no_1 * no_2}")
        elif operation == "/":
            if no_2 == 0:
                print("Division by zero is undefined.")
            else:
                print(f"The quotient of {no_1} / {no_2} is {no_1 / no_2}")
        else:
            print("Invalid operation. Please use +, -, * or /.")
    except ValueError:
        print("Invalid input. Please enter numeric values only.")


if __name__ == "__main__":
    calculator()
