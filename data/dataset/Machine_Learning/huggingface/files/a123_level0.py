def extract_single_elements(tuple_list):
    """
    Extract elements that occur singly in the given tuple list.

    Parameters:
    tuple_list (list of tuples): A list of tuples containing elements.

    Returns:
    list: A list of elements that occur only once in the tuple list.
    """
    # Step 1: Flatten the tuple list into a single list of elements
    flattened_list = [item for tup in tuple_list for item in tup]

    # Step 2: Count the frequency of each element in the flattened list
    frequency_dict = {}
    for element in flattened_list:
        if element in frequency_dict:
            frequency_dict[element] += 1
        else:
            frequency_dict[element] = 1

    # Step 3: Extract elements that occur only once
    single_elements = [element for element, count in frequency_dict.items() if count == 1]

    return single_elements


# Example usage
if __name__ == "__main__":
    # Test cases
    test_case_1 = [(1, 2, 3), (2, 3, 4), (3, 4, 5)]  # Expected: [1, 5]
    test_case_2 = [("a", "b"), ("b", "c"), ("c", "d")]  # Expected: ["a", "d"]
    test_case_3 = [(10,), (10,), (20,)]  # Expected: [20]
    test_case_4 = []  # Edge case: Empty list, Expected: []

    # Run tests
    print("Test Case 1:", extract_single_elements(test_case_1))  # Output: [1, 5]
    print("Test Case 2:", extract_single_elements(test_case_2))  # Output: ["a", "d"]
    print("Test Case 3:", extract_single_elements(test_case_3))  # Output: [20]
    print("Test Case 4:", extract_single_elements(test_case_4))  # Output: []
