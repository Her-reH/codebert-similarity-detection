def is_increasing(sequence: list) -> bool:
    """
    Check whether a sequence of numbers has an increasing trend.

    Parameters:
    sequence (list): A list of numbers (integers or floats).

    Returns:
    bool: True if the sequence is strictly increasing, False otherwise.
    """
    # Edge case: If the sequence is empty or has only one element, it cannot be increasing.
    if not sequence or len(sequence) == 1:
        return False

    # Iterate through the sequence and check if each element is less than the next.
    for i in range(len(sequence) - 1):
        if sequence[i] >= sequence[i + 1]:
            return False  # If any element is not less than the next, it's not increasing.

    # If the loop completes without finding any violations, the sequence is increasing.
    return True


# Test cases to verify the function
if __name__ == "__main__":
    # Test case 1: Strictly increasing sequence
    test1 = [1, 2, 3, 4, 5]
    print(f"Test 1: {test1} -> {is_increasing(test1)}")  # Expected: True

    # Test case 2: Non-increasing sequence
    test2 = [5, 3, 2, 1]
    print(f"Test 2: {test2} -> {is_increasing(test2)}")  # Expected: False

    # Test case 3: Sequence with duplicates (not strictly increasing)
    test3 = [1, 2, 2, 3]
    print(f"Test 3: {test3} -> {is_increasing(test3)}")  # Expected: False

    # Test case 4: Empty sequence
    test4 = []
    print(f"Test 4: {test4} -> {is_increasing(test4)}")  # Expected: False

    # Test case 5: Single-element sequence
    test5 = [42]
    print(f"Test 5: {test5} -> {is_increasing(test5)}")  # Expected: False

    # Test case 6: Sequence with negative numbers (strictly increasing)
    test6 = [-5, -3, 0, 2]
    print(f"Test 6: {test6} -> {is_increasing(test6)}")  # Expected: True
