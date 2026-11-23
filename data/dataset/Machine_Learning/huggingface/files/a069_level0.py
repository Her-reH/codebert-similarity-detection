def is_difference_of_squares(n: int) -> bool:
    """
    Check if a given number can be represented as the difference of two squares.

    Parameters:
    n (int): The number to check.

    Returns:
    bool: True if the number can be represented as the difference of two squares, False otherwise.
    """
    # Edge case: If n is negative, it cannot be represented as the difference of squares
    if n < 0:
        return False

    # A number can be represented as the difference of two squares if:
    # 1. It is odd, or
    # 2. It is divisible by 4
    return n % 2 != 0 or n % 4 == 0


# Test cases
if __name__ == "__main__":
    test_cases = [
        3,  # True (2² - 1² = 4 - 1 = 3)
        4,  # False (cannot be expressed as the difference of two squares)
        5,  # True (3² - 2² = 9 - 4 = 5)
        8,  # True (3² - 1² = 9 - 1 = 8)
        12, # False
        15, # True (4² - 1² = 16 - 1 = 15)
        0,  # True (0² - 0² = 0)
        -1, # False (negative numbers cannot be expressed as the difference of squares)
    ]

    for num in test_cases:
        result = is_difference_of_squares(num)
        print(f"Number: {num}, Can be represented as difference of squares: {result}")
