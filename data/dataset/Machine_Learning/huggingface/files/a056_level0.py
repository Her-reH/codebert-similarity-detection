def assign_frequency_to_tuples(tuple_list: list[tuple]) -> dict[tuple, int]:
    """
    Assigns frequency to each tuple in the given tuple list.

    Parameters:
    tuple_list (list[tuple]): A list of tuples.

    Returns:
    dict[tuple, int]: A dictionary where keys are tuples and values are their frequencies.
    """
    # Initialize an empty dictionary to store tuple frequencies
    frequency_dict = {}

    # Iterate through each tuple in the list
    for t in tuple_list:
        # If the tuple is already in the dictionary, increment its count
        if t in frequency_dict:
            frequency_dict[t] += 1
        # Otherwise, add the tuple to the dictionary with a count of 1
        else:
            frequency_dict[t] = 1

    return frequency_dict


# Example usage and testing
if __name__ == "__main__":
    # Test cases
    test_cases = [
        [(1, 2), (3, 4), (1, 2), (5, 6)],  # Normal case with duplicates
        [],                                 # Empty list
        [(1, 2), (3, 4), (5, 6)],           # All unique tuples
        [(1, 2), (1, 2), (1, 2)],           # All tuples are the same
        [(1,), (2,), (1,), (3,), (2,)]      # Tuples with single elements
    ]

    for test in test_cases:
        result = assign_frequency_to_tuples(test)
        print(f"Input: {test}")
        print(f"Frequencies: {result}")
        print("---")
