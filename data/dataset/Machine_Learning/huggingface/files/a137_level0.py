def is_palindrome(n: int) -> bool:
    """
    Check if a number is a palindrome.

    Parameters:
    n (int): The number to check.

    Returns:
    bool: True if the number is a palindrome, False otherwise.
    """
    # Convert the number to a string and compare it to its reverse
    return str(n) == str(n)[::-1]


def previous_palindrome(number: int) -> int | None:
    """
    Find the previous palindrome of a specified number.

    Parameters:
    number (int): The number to find the previous palindrome for.

    Returns:
    int | None: The previous palindrome, or None if no valid palindrome exists.
    """
    # Handle edge case: numbers less than 0 have no previous palindrome
    if number < 0:
        return None

    # Start checking from the number - 1 and go backwards
    for i in range(number - 1, -1, -1):
        if is_palindrome(i):
            return i

    # If no palindrome is found (e.g., for number = 0), return None
    return None


# Example usage and testing
if __name__ == "__main__":
    test_cases = [
        123,  # Expected: 121
        121,  # Expected: 111
        10,   # Expected: 9
        1,    # Expected: 0
        0,    # Expected: None
        -5,   # Expected: None
        9999, # Expected: 9889
    ]

    for num in test_cases:
        result = previous_palindrome(num)
        print(f"Input: {num}, Previous Palindrome: {result}")
