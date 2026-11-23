def extract_min_index(tuples_list: list[tuple]) -> tuple:
    """
    Extracts the tuple with the minimum value from a list of tuples based on the first element of each tuple.

    Parameters:
    tuples_list (list[tuple]): A list of tuples where each tuple contains at least one element.

    Returns:
    tuple: The tuple with the minimum first element. Returns None if the list is empty.
    """
    # Handle edge case: empty list
    if not tuples_list:
        return None

    # Initialize the minimum tuple with the first tuple in the list
    min_tuple = tuples_list[0]

    # Iterate through the list to find the tuple with the minimum first element
    for current_tuple in tuples_list:
        if current_tuple[0] < min_tuple[0]:
            min_tuple = current_tuple

    return min_tuple

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        [(3, 'apple'), (1, 'banana'), (2, 'cherry')],  # Normal case
        [],                                             # Empty list
        [(5, 'dog')],                                   # Single tuple
        [(4, 'cat'), (4, 'dog'), (4, 'bird')],          # Duplicate minimum values
        [(-1, 'zebra'), (0, 'lion'), (1, 'tiger')]      # Negative values
    ]

    for test in test_cases:
        result = extract_min_index(test)
        print(f"Input: {test}")
        print(f"Tuple with minimum index: {result}")
        print("---")
