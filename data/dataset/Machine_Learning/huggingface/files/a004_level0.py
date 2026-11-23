def find_minimum(num1: int | float, num2: int | float) -> int | float:
    """
    Find the minimum of two numbers.

    Parameters:
    num1 (int | float): The first number.
    num2 (int | float): The second number.

    Returns:
    int | float: The smaller of the two numbers.
    """
    # Use the built-in min function for simplicity and efficiency
    return min(num1, num2)

# Example usage
if __name__ == "__main__":
    # Test cases to verify the function
    test_cases = [
        (3, 5),          # Positive integers
        (-1, -5),        # Negative integers
        (0, 0),          # Both numbers are zero
        (3.5, 2.7),      # Floating-point numbers
        (-3.2, 1.8),     # One negative, one positive
        (100, 100),      # Both numbers are equal
    ]

    for num1, num2 in test_cases:
        result = find_minimum(num1, num2)
        print(f"Input: {num1}, {num2}")
        print(f"Minimum: {result}")
        print("---")
