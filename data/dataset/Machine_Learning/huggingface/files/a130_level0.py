def find_common_index_elements(list1: list, list2: list, list3: list) -> list:
    """
    Find elements that are common at the same index across three lists.

    Parameters:
    list1 (list): The first list.
    list2 (list): The second list.
    list3 (list): The third list.

    Returns:
    list: A list of elements that are common at the same index across all three lists.
    """
    # Initialize an empty list to store common elements
    common_elements = []

    # Determine the minimum length of the three lists to avoid index errors
    min_length = min(len(list1), len(list2), len(list3))

    # Iterate through the lists up to the minimum length
    for i in range(min_length):
        # Check if the elements at the current index are the same in all three lists
        if list1[i] == list2[i] == list3[i]:
            # If they are the same, add the element to the common_elements list
            common_elements.append(list1[i])

    return common_elements


# Example usage
if __name__ == "__main__":
    # Test cases
    test_case_1 = ([1, 2, 3], [1, 2, 3], [1, 2, 3])  # All elements are common
    test_case_2 = ([1, 2, 3], [4, 2, 6], [7, 2, 9])  # Only middle element is common
    test_case_3 = ([1, 2], [3, 4], [5, 6])           # No common elements
    test_case_4 = ([], [], [])                       # Empty lists
    test_case_5 = ([1, 2, 3], [1, 2], [1, 2, 3])     # Lists of different lengths

    # Run test cases
    for test in [test_case_1, test_case_2, test_case_3, test_case_4, test_case_5]:
        result = find_common_index_elements(*test)
        print(f"Input: {test}")
        print(f"Common index elements: {result}")
        print("---")
