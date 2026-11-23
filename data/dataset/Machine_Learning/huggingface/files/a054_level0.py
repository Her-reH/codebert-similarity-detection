from collections import defaultdict

def frequency_count(list_of_lists):
    """
    Calculate the frequency count of elements in a list of lists.

    Parameters:
    list_of_lists (list of list): A list containing multiple lists.

    Returns:
    dict: A dictionary where keys are elements and values are their frequencies.
    """
    # Initialize a dictionary to store frequencies
    frequency_dict = defaultdict(int)

    # Iterate through each list in the list of lists
    for inner_list in list_of_lists:
        # Iterate through each element in the inner list
        for element in inner_list:
            # Increment the frequency count for the element
            frequency_dict[element] += 1

    return dict(frequency_dict)

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        [[1, 2, 3], [2, 3, 4], [3, 4, 5]],  # Normal case
        [[], [1, 2], [1]],                  # Empty list and duplicates
        [[1, 1, 1], [2, 2], [3]],           # Repeated elements
        [],                                 # Empty list of lists
        [[1]],                              # Single element
    ]

    for test in test_cases:
        result = frequency_count(test)
        print(f"Input: {test}")
        print(f"Frequency Count: {result}")
        print("---")
