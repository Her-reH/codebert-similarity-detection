def last_digit_factorial(n: int) -> int:
    """
    Find the last digit of the factorial of a given number.

    Parameters:
    n (int): The number for which to compute the factorial's last digit.

    Returns:
    int: The last digit of the factorial of n.
    """
    # Edge case: Factorial is not defined for negative numbers
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")

    # Factorial of 0 and 1 is 1, so the last digit is 1
    if n == 0 or n == 1:
        return 1

    # For numbers >= 5, the factorial will always end with 0
    if n >= 5:
        return 0

    # For numbers 2, 3, and 4, compute the factorial directly
    factorial = 1
    for i in range(2, n + 1):
        factorial *= i

    # Return the last digit of the computed factorial
    return factorial % 10


# Test cases
if __name__ == "__main__":
    test_cases = [0, 1, 2, 3, 4, 5, 6, 10, 15, -1]
    for num in test_cases:
        try:
            result = last_digit_factorial(num)
            print(f"Last digit of {num}! is: {result}")
        except ValueError as e:
            print(f"Error for {num}: {e}")
