def sum_even_at_even_positions(arr: list) -> int:
    """
    Calculate the sum of even numbers located at even positions (1-based indexing) in a list.

    Parameters:
    arr (list): A list of integers.

    Returns:
    int: The sum of even numbers at even positions.
    """
    total_sum = 0  # Initialize the sum to 0

    # Iterate through the list with 1-based indexing
    for index, num in enumerate(arr, start=1):
        # Check if the position is even and the number is even
        if index % 2 == 0 and num % 2 == 0:
            total_sum += num  # Add the number to the sum

    return total_sum


# Example usage and testing
if __name__ == "__main__":
    # Test cases
    test_cases = [
        [1, 2, 3, 4, 5, 6],  # Even numbers at even positions: 2 (pos 2), 4 (pos 4), 6 (pos 6) → Sum = 12
        [10, 20, 30, 40],    # Even numbers at even positions: 20 (pos 2), 40 (pos 4) → Sum = 60
        [1, 3, 5, 7],        # No even numbers → Sum = 0
        [],                  # Empty list → Sum = 0
        [2, 4, 6, 8],        # All even numbers at even positions → Sum = 4 + 8 = 12
        [1, 2, 2, 3, 4, 4]   # Even numbers at even positions: 2 (pos 2), 4 (pos 6) → Sum = 6
    ]

    for test in test_cases:
        result = sum_even_at_even_positions(test)
        print(f"Input: {test}")
        print(f"Sum of even numbers at even positions: {result}")
        print("---")
