def find_largest_negative(numbers: list) -> int | None:
    """
    Find the largest negative number in a list of integers.

    Parameters:
    numbers (list): A list of integers.

    Returns:
    int | None: The largest negative number, or None if no negative numbers are found.
    """
    # Initialize a variable to store the largest negative number
    largest_negative = None

    # Iterate through each number in the list
    for num in numbers:
        # Check if the number is negative
        if num < 0:
            # If largest_negative is None or the current number is greater than largest_negative
            if largest_negative is None or num > largest_negative:
                largest_negative = num  # Update largest_negative

    return largest_negative


# Test cases to verify the function
if __name__ == "__main__":
    test_cases = [
        [3, -1, -5, 7, -4, 2],  # Normal case with multiple negatives
        [1, 2, 3, 4],            # No negative numbers
        [],                      # Empty list
        [-10, -20, -30],         # All negative numbers
        [0, 0, 0],               # Zeros only
        [-1, -1, -1],            # All negatives are the same
        [5, -3, 0, -8, -2]       # Mixed positive, negative, and zero
    ]

    for test in test_cases:
        result = find_largest_negative(test)
        print(f"Input: {test}")
        print(f"Largest negative: {result}")
        print("---")
