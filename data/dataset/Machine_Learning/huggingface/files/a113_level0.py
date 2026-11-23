def join_similar_tuples(tuples_list):
    """
    Join tuples if they have the same initial element.

    Parameters:
    tuples_list (list): A list of tuples to process.

    Returns:
    list: A list of tuples where tuples with the same initial element are joined.
    """
    # Dictionary to group tuples by their initial element
    grouped = {}

    # Iterate through the list of tuples
    for tup in tuples_list:
        if not tup:  # Skip empty tuples
            continue
        key = tup[0]  # First element is the key
        if key not in grouped:
            grouped[key] = [key]  # Initialize with the key
        # Append the rest of the tuple elements
        grouped[key].extend(tup[1:])

    # Convert the dictionary back into a list of tuples
    result = [tuple(values) for values in grouped.values()]
    return result

# Example usage
if __name__ == "__main__":
    test_cases = [
        [(1, 'a'), (1, 'b'), (2, 'c'), (3, 'd'), (2, 'e')],  # Normal case
        [],  # Empty list
        [(1,)],  # Single-element tuples
        [(1, 'a'), (1, 'a')],  # Duplicate tuples
        [(1, 'a'), (2, 'b'), (1, 'c')],  # Mixed order
    ]

    for test in test_cases:
        print(f"Input: {test}")
        print(f"Output: {join_similar_tuples(test)}")
        print("---")
