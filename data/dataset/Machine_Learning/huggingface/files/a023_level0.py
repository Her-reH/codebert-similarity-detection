def is_power_of_two(x: int) -> bool:
    """
    Check if a number is a power of two.

    Parameters:
    x (int): The number to check.

    Returns:
    bool: True if x is a power of two, False otherwise.
    """
    return (x != 0) and (x & (x - 1)) == 0

def find_nth_polite_number(n: int) -> int:
    """
    Find the nth polite number.

    Parameters:
    n (int): The position of the polite number to find.

    Returns:
    int: The nth polite number.

    Raises:
    ValueError: If n is less than or equal to 0.
    """
    if n <= 0:
        raise ValueError("n must be a positive integer.")

    polite_count = 0
    current_number = 1

    while polite_count < n:
        if not is_power_of_two(current_number):
            polite_count += 1
        current_number += 1

    return current_number - 1

# Test cases
if __name__ == "__main__":
    test_cases = [1, 2, 5, 10, 20]
    for n in test_cases:
        result = find_nth_polite_number(n)
        print(f"The {n}th polite number is: {result}")
