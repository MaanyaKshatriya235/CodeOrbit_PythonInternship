"""CodeOrbit Tech - Task 1: Simple Calculator"""


# ---------- Arithmetic functions ----------
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    # Raises ZeroDivisionError if b is 0; handled in main()
    return a / b


def modulus(a, b):
    return a % b


def power(a, b):
    return a ** b


# Map the menu choice to (symbol, function)
OPERATIONS = {
    "1": ("+", add),
    "2": ("-", subtract),
    "3": ("*", multiply),
    "4": ("/", divide),
    "5": ("%", modulus),
    "6": ("**", power),
}


def show_menu():
    """Print the list of available operations."""
    print("\n===== SIMPLE CALCULATOR =====")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Modulus (%)")
    print("6. Power (**)")
    print("7. Exit")


def get_number(prompt):
    """Keep asking until the user enters a valid number."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a number.")


def main():
    while True:
        show_menu()
        choice = input("Choose an option (1-7): ").strip()

        # Exit option
        if choice == "7":
            print("Goodbye!")
            break

        # Validate menu choice
        if choice not in OPERATIONS:
            print("Invalid choice! Please select 1-7.")
            continue

        # Take user input
        num1 = get_number("Enter first number: ")
        num2 = get_number("Enter second number: ")

        symbol, func = OPERATIONS[choice]

        # Perform the calculation and handle errors
        try:
            result = func(num1, num2)
            print(f"\nResult: {num1} {symbol} {num2} = {result}")
        except ZeroDivisionError:
            print("\nError: Cannot divide by zero!")
        except OverflowError:
            print("\nError: Result is too large to calculate!")


if __name__ == "__main__":
    main()
