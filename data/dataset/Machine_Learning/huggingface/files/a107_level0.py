def find_min_length_sublist(sublists: list) -> list:
    """
    Find the sublist with the minimum length from a list of sublists.

    Parameters:
    sublists (list): A list of sublists, where each sublist contains elements.

    Returns:
    list: The sublist with the minimum length. If multiple sublists have the same minimum length,
          the first one encountered is returned. Returns None if the input list is empty.
    """
    # Handle edge case: empty input list
    if not sublists:
        return None

    # Initialize variables to track the minimum length and the corresponding sublist
    min_length = float('inf')  # Start with infinity to ensure any sublist is shorter
    min_sublist = None

    # Iterate through each sublist to find the one with the minimum length
    for sublist in sublists:
        current_length = len(sublist)
        if current_length < min_length:
            min_length = current_length
            min_sublist = sublist

    return min_sublist

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        [[1, 2, 3], [4, 5], [6]],  # Normal case
        [[], [1], [2, 3]],         # Edge case: empty sublist
        [[1]],                     # Single sublist
        [],                        # Empty input list
        [[1, 2], [3, 4], [5, 6]]   # All sublists have the same length
    ]

    for test in test_cases:
        result = find_min_length_sublist(test)
        print(f"Input: {test}")
        print(f"Sublist with minimum length: {result}")
        print("---")
