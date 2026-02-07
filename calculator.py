# calculator.py
# Simple Calculator Functions
# Author: [Your Name]
# Date: [Today's Date]

def add(a, b):
    """
    Add two numbers
    
    Args:
        a (float): First number
        b (float): Second number
    
    Returns:
        float: Sum of a and b
    """
    return a + b


def subtract(a, b):
    """
    Subtract b from a
    
    Args:
        a (float): First number
        b (float): Second number
    
    Returns:
        float: Difference of a and b
    """
    return a - b


def multiply(a, b):
    """
    Multiply two numbers
    
    Args:
        a (float): First number
        b (float): Second number
    
    Returns:
        float: Product of a and b
    """
    return a * b


def divide(a, b):
    """
    Divide a by b
    
    Args:
        a (float): Numerator
        b (float): Denominator
    
    Returns:
        float: Quotient of a and b
    
    Raises:
        ValueError: If b is zero
    """
    if b == 0:
        raise ValueError("Cannot divide by zero!")
    return a / b


def power(a, b):
    """
    Raise a to the power of b
    
    Args:
        a (float): Base
        b (float): Exponent
    
    Returns:
        float: a raised to power b
    """
    return a ** b


def main():
    """
    Main function to test calculator functions
    """
    print("=" * 50)
    print("SIMPLE CALCULATOR")
    print("=" * 50)
    
    # Test addition
    print(f"\n5 + 3 = {add(5, 3)}")
    
    # Test subtraction
    print(f"10 - 4 = {subtract(10, 4)}")
    
    # Test multiplication
    print(f"7 * 6 = {multiply(7, 6)}")
    
    # Test division
    print(f"15 / 3 = {divide(15, 3)}")
    
    # Test power
    print(f"2 ^ 8 = {power(2, 8)}")
    
    print("\n" + "=" * 50)
    print("All calculations completed successfully!")
    print("=" * 50)


if __name__ == "__main__":
    main()
