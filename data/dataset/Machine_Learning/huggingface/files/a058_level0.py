def list_difference(list1: list, list2: list) -> list:
    """
    Get the difference between two lists, i.e., elements in list1 that are not in list2.

    Parameters:
    list1 (list): The first list.
    list2 (list): The second list.

    Returns:
    list: A list of elements in list1 that are not in list2.
    """
    # Use a set for efficient lookup of elements in list2
    set2 = set(list2)
    # Use list comprehension to filter elements in list1 that are not in set2
    difference = [item for item in list1 if item not in set2]
    return difference

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        ([1, 2, 3, 4], [3, 4, 5, 6]),  # Normal case
        ([], [1, 2, 3]),               # Empty list1
        ([1, 2, 3], []),               # Empty list2
        ([1, 1, 2, 2], [2, 3]),        # Duplicates in list1
        ([1, 2, 3], [1, 2, 3]),        # Identical lists
        ([1, 2, 3], [4, 5, 6]),        # No common elements
    ]

    for list1, list2 in test_cases:
        result = list_difference(list1, list2)
        print(f"List1: {list1}")
        print(f"List2: {list2}")
        print(f"Difference: {result}")
        print("---")
