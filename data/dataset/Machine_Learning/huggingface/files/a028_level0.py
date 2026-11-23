def is_monotonic(arr: list) -> bool:
    """
    Check if the given array is monotonic.

    An array is monotonic if it is either entirely non-increasing or non-decreasing.

    Parameters:
    arr (list): A list of integers or floats.

    Returns:
    bool: True if the array is monotonic, False otherwise.
    """
    # Handle edge cases: empty array or array with 1 element
    if not arr or len(arr) == 1:
        return True

    # Initialize flags to track increasing and decreasing trends
    is_increasing = True
    is_decreasing = True

    # Iterate through the array to check trends
    for i in range(1, len(arr)):
        if arr[i] > arr[i - 1]:
            is_decreasing = False  # Not decreasing
        if arr[i] < arr[i - 1]:
            is_increasing = False  # Not increasing

        # Early exit if both flags are False
        if not is_increasing and not is_decreasing:
            return False

    # If either flag is still True, the array is monotonic
    return is_increasing or is_decreasing


# Example usage and testing
if __name__ == "__main__":
    test_cases = [
        [1, 2, 3, 4, 5],  # Monotonic increasing
        [5, 4, 3, 2, 1],  # Monotonic decreasing
        [1, 1, 1, 1],     # All elements equal (monotonic)
        [1, 3, 2, 4],     # Not monotonic
        [],               # Empty array
        [42],             # Single element
        [1, 2, 2, 3],     # Non-decreasing with duplicates
        [3, 2, 2, 1]      # Non-increasing with duplicates
    ]

    for test in test_cases:
        result = is_monotonic(test)
        print(f"Input: {test}")
        print(f"Is monotonic? {result}")
        print("---")
