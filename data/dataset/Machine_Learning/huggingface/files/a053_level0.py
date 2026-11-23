def group_key_value_pairs(pairs: list[tuple]) -> dict:
    """
    Groups a sequence of key-value pairs into a dictionary of lists.

    Parameters:
    pairs (list[tuple]): A list of tuples where each tuple is a key-value pair.

    Returns:
    dict: A dictionary where each key maps to a list of values.
    """
    # Initialize an empty dictionary to store the grouped results
    grouped_dict = {}

    # Iterate through each key-value pair in the input list
    for key, value in pairs:
        # If the key is already in the dictionary, append the value to its list
        if key in grouped_dict:
            grouped_dict[key].append(value)
        # If the key is not in the dictionary, create a new list with the value
        else:
            grouped_dict[key] = [value]

    return grouped_dict


# Example usage and testing
if __name__ == "__main__":
    # Test case 1: Normal input
    pairs1 = [("a", 1), ("b", 2), ("a", 3), ("c", 4), ("b", 5)]
    print(group_key_value_pairs(pairs1))  # Output: {'a': [1, 3], 'b': [2, 5], 'c': [4]}

    # Test case 2: Empty input
    pairs2 = []
    print(group_key_value_pairs(pairs2))  # Output: {}

    # Test case 3: Single key with multiple values
    pairs3 = [("x", 10), ("x", 20), ("x", 30)]
    print(group_key_value_pairs(pairs3))  # Output: {'x': [10, 20, 30]}

    # Test case 4: All keys are unique
    pairs4 = [("one", 1), ("two", 2), ("three", 3)]
    print(group_key_value_pairs(pairs4))  # Output: {'one': [1], 'two': [2], 'three': [3]}
