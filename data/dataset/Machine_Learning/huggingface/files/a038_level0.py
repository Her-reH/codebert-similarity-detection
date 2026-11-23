def are_arrays_equal(arr1: list, arr2: list) -> bool:
    """
    Check if two arrays are equal.

    Parameters:
    arr1 (list): The first array to compare.
    arr2 (list): The second array to compare.

    Returns:
    bool: True if the arrays are equal, False otherwise.
    """
    # Edge case: If the lengths of the arrays are different, they cannot be equal
    if len(arr1) != len(arr2):
        return False

    # Compare each element of the arrays
    for i in range(len(arr1)):
        if arr1[i] != arr2[i]:
            return False

    # If all elements are equal, return True
    return True

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        ([1, 2, 3], [1, 2, 3]),  # Equal arrays
        ([1, 2, 3], [3, 2, 1]),  # Same elements, different order
        ([], []),                # Empty arrays
        ([1, 2], [1, 2, 3]),     # Different lengths
        ([1, 2, 3], [1, 2, 4]),  # One different element
        (["a", "b"], ["a", "b"]),# Arrays with strings
        ([1.0, 2.0], [1, 2])     # Arrays with different types
    ]

    for arr1, arr2 in test_cases:
        result = are_arrays_equal(arr1, arr2)
        print(f"Array 1: {arr1}")
        print(f"Array 2: {arr2}")
        print(f"Are equal? {result}")
        print("---")
