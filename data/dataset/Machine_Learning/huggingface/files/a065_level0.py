def count_sublists_with_element(lst, element):
    """
    Count the number of sublists in a list that contain a specific element.

    Parameters:
    lst (list): The input list.
    element: The element to search for in sublists.

    Returns:
    int: The number of sublists containing the element.
    """
    count = 0  # Initialize the counter

    # Iterate through all possible starting indices of sublists
    for start in range(len(lst)):
        # Iterate through all possible ending indices of sublists
        for end in range(start + 1, len(lst) + 1):
            # Extract the sublist from start to end
            sublist = lst[start:end]
            # Check if the element is in the sublist
            if element in sublist:
                count += 1  # Increment the counter

    return count

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        ([1, 2, 3, 4], 2),  # Sublists: [1,2], [1,2,3], [1,2,3,4], [2], [2,3], [2,3,4]
        ([1, 1, 1], 1),     # All sublists contain 1
        ([], 5),            # Empty list
        ([1, 2, 3], 4),     # No sublists contain 4
        ([1, 2, 2, 1], 2),  # Sublists: [1,2], [1,2,2], [1,2,2,1], [2], [2,2], [2,2,1], [2], [2,1]
    ]

    for lst, element in test_cases:
        result = count_sublists_with_element(lst, element)
        print(f"List: {lst}, Element: {element}, Sublists containing element: {result}")
