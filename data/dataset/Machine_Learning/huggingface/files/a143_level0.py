def find_first_factorial_divisible_by(x: int) -> int:
    """
    Find the first natural number whose factorial is divisible by x.

    Parameters:
    x (int): The integer to check divisibility against.

    Returns:
    int: The first natural number whose factorial is divisible by x.

    Raises:
    ValueError: If x is less than or equal to 0.
    """
    # Handle edge case: x must be a positive integer
    if x <= 0:
        raise ValueError("x must be a positive integer.")

    # Initialize variables
    factorial = 1  # Start with 1! = 1
    n = 1          # Start with the first natural number

    # Iterate through natural numbers and compute factorials
    while True:
        if factorial % x == 0:
            return n  # Return the first n where factorial is divisible by x
        n += 1        # Move to the next natural number
        factorial *= n  # Update factorial to n!

# Example usage
if __name__ == "__main__":
    test_cases = [
        6,  # Expected output: 3 (3! = 6 is divisible by 6)
        10, # Expected output: 5 (5! = 120 is divisible by 10)
        1,  # Expected output: 1 (1! = 1 is divisible by 1)
        7,  # Expected output: 7 (7! = 5040 is divisible by 7)
        0,  # Edge case: should raise ValueError
        -5  # Edge case: should raise ValueError
    ]

    for x in test_cases:
        try:
            result = find_first_factorial_divisible_by(x)
            print(f"The first natural number whose factorial is divisible by {x} is: {result}")
        except ValueError as e:
            print(f"Error for x = {x}: {e}")
