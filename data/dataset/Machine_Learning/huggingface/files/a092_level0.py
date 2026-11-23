def is_valid_tuple(t: tuple, valid_values: set) -> bool:
    """
    Check if all elements in the given tuple are valid values.

    Parameters:
    t (tuple): The tuple to validate.
    valid_values (set): A set of valid values to check against.

    Returns:
    bool: True if all elements in the tuple are valid, False otherwise.
    """
    # Edge case: If the tuple is empty, it is considered valid
    if not t:
        return True

    # Check if all elements in the tuple are in the valid_values set
    for element in t:
        if element not in valid_values:
            return False  # Invalid element found

    return True  # All elements are valid

# Example usage
if __name__ == "__main__":
    # Define a set of valid values
    valid_values = {1, 2, 3, 4, 5}

    # Test cases
    test_cases = [
        (1, 2, 3),          # Valid tuple
        (1, 6, 3),          # Invalid tuple (6 is not in valid_values)
        (),                 # Empty tuple (considered valid)
        (2, 4, 5, 1),       # Valid tuple
        (7, 8),             # Invalid tuple (7 and 8 are not in valid_values)
        (3, 3, 3)           # Valid tuple (duplicates are allowed)
    ]

    for test in test_cases:
        result = is_valid_tuple(test, valid_values)
        print(f"Tuple: {test}")
        print(f"Is valid? {result}")
        print("---")
