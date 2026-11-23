def are_consecutive_numbers(arr: list) -> bool:
    """
    Check if the given list contains consecutive numbers.

    Parameters:
    arr (list): A list of integers.

    Returns:
    bool: True if the list contains consecutive numbers, False otherwise.
    """
    # Handle edge case: empty list or single element
    if not arr or len(arr) == 1:
        return True  # By definition, an empty list or single element is considered consecutive

    # Remove duplicates to handle cases with repeated numbers
    unique_numbers = list(set(arr))
    unique_numbers.sort()  # Sort the list to check for consecutiveness

    # Check if the difference between the first and last element is equal to the length minus 1
    if unique_numbers[-1] - unique_numbers[0] == len(unique_numbers) - 1:
        return True
    else:
        return False

# Example usage
if __name__ == "__main__":
    test_cases = [
        [5, 2, 3, 1, 4],  # Consecutive numbers
        [1, 2, 3, 5],     # Non-consecutive numbers
        [],               # Empty list
        [7],              # Single element
        [3, 3, 3, 3],     # All elements are the same
        [10, 12, 11],     # Consecutive numbers in unsorted order
        [1, 3, 2, 4, 6]   # Non-consecutive numbers
    ]

    for test in test_cases:
        result = are_consecutive_numbers(test)
        print(f"Input: {test}")
        print(f"Are consecutive numbers? {result}")
        print("---")
