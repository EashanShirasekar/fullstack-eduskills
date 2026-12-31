"""A simple module for basic calculator operations."""


def add(a, b):
    """Returns the sum of two numbers."""
    return a + b


def subtract(a, b):
    """Returns the difference between two numbers (a - b)."""
    return a - b


def multiply(a, b):
    """Returns the product of two numbers."""
    return a * b


def divide(a, b):
    """Returns a / b. Handles division by zero."""
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a / b


if __name__ == "__main__":
    print("Testing calculator_ops module...")
    print(f"5 + 3 = {add(5, 3)}")
    print(f"10 - 4 = {subtract(10, 4)}")
    print(f"6 * 7 = {multiply(6, 7)}")
    print(f"15 / 3 = {divide(15, 3)}")
    print(f"10 / 0 = {divide(10, 0)}")
