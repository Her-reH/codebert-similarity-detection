def flatten_list(nested_list):
    """
    Flatten a nested list structure into a single list.

    Parameters:
    nested_list (list): A list that may contain nested lists.

    Returns:
    list: A flattened list with all elements from the nested structure.
    """
    # Initialize an empty list to store the flattened result
    flattened = []

    # Helper function to recursively traverse and flatten the nested list
    def _flatten(element):
        # If the element is a list, recursively flatten it
        if isinstance(element, list):
            for item in element:
                _flatten(item)
        else:
            # If the element is not a list, add it to the flattened result
            flattened.append(element)

    # Start the flattening process with the input nested list
    _flatten(nested_list)

    return flattened


# Example usage and testing
if __name__ == "__main__":
    # Test cases
    test_cases = [
        [1, [2, [3, 4], 5]],  # Nested list
        [[1, 2], [3, 4], [5]],  # List of lists
        [1, 2, 3, 4, 5],        # Already flat list
        [],                     # Empty list
        [[[[1]]]],              # Deeply nested list
        [1, [2, [3, [4, [5]]]]] # Mixed nesting
    ]

    for test in test_cases:
        result = flatten_list(test)
        print(f"Input: {test}")
        print(f"Flattened: {result}")
        print("---")
