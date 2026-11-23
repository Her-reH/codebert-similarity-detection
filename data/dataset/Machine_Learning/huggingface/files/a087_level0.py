def is_subset(arr1: list, arr2: list) -> bool:
    """
    Check if arr1 is a subset of arr2.

    Parameters:
    arr1 (list): The potential subset array.
    arr2 (list): The main array to check against.

    Returns:
    bool: True if arr1 is a subset of arr2, False otherwise.
    """
    # Handle edge cases
    if not arr1:  # Empty array is always a subset
        return True
    if not arr2:  # If arr2 is empty, arr1 can only be a subset if it's also empty
        return not arr1

    # Convert arr2 to a set for O(1) lookups
    arr2_set = set(arr2)

    # Check if all elements in arr1 exist in arr2
    for element in arr1:
        if element not in arr2_set:
            return False

    return True


# Example usage and testing
if __name__ == "__main__":
    # Test cases
    test_cases = [
        ([1, 2, 3], [1, 2, 3, 4, 5]),  # True, arr1 is a subset of arr2
        ([1, 2, 6], [1, 2, 3, 4, 5]),  # False, 6 is not in arr2
        ([], [1, 2, 3]),               # True, empty array is always a subset
        ([1, 2, 3], []),               # False, arr1 is not empty but arr2 is
        ([1, 1, 2], [1, 2, 3, 4]),     # True, duplicates in arr1 are handled
        ([1, 2, 3], [3, 2, 1]),        # True, order doesn't matter
    ]

    for arr1, arr2 in test_cases:
        result = is_subset(arr1, arr2)
        print(f"Is {arr1} a subset of {arr2}? {result}")
