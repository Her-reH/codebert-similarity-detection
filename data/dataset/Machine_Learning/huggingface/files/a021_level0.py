def find_min_indices(arr: list) -> list:
    """
    Find all index positions of the minimum values in a given list.

    Parameters:
    arr (list): A list of comparable elements (e.g., integers, floats).

    Returns:
    list: A list of indices where the minimum value occurs.
    """
    # Handle edge case: empty list
    if not arr:
        return []

    # Find the minimum value in the list
    min_value = min(arr)

    # Find all indices where the minimum value occurs
    min_indices = [index for index, value in enumerate(arr) if value == min_value]

    return min_indices

# Example usage
if __name__ == "__main__":
    test_cases = [
        [3, 1, 5, 1, 2],  # Multiple occurrences of the minimum value
        [7, 8, 9],        # Single occurrence of the minimum value
        [],               # Empty list
        [5],              # Single element
        [2, 2, 2, 2],     # All elements are the same
        [4, 3, 2, 1, 0, 1, 2, 3, 4]  # Minimum value in the middle
    ]

    for test in test_cases:
        result = find_min_indices(test)
        print(f"Input: {test}")
        print(f"Indices of minimum value: {result}")
        print("---")
