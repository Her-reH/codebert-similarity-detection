def sort_lists_by_length_and_value(list_of_lists: list[list]) -> list[list]:
    """
    Sort a list of lists by their length and then by their values.

    Parameters:
    list_of_lists (list[list]): A list containing sublists to be sorted.

    Returns:
    list[list]: The sorted list of lists.
    """
    # Use the sorted() function with a custom key
    # First, sort by length (len(x)), then by the list itself (x) for lexicographical order
    return sorted(list_of_lists, key=lambda x: (len(x), x))

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        [[1, 2, 3], [4, 5], [6], [1, 2], [7, 8, 9]],  # Varying lengths and values
        [[], [1], [1, 2], [1, 2, 3]],                 # Includes empty list
        [[2, 3], [1, 2], [2, 3], [1, 2]],             # Same lengths, different values
        [[1], [1], [1]],                              # All lists are identical
        [[3, 2, 1], [1, 2, 3], [2, 3, 1]]             # Same lengths, different orders
    ]

    for test in test_cases:
        print(f"Input: {test}")
        result = sort_lists_by_length_and_value(test)
        print(f"Sorted: {result}")
        print("---")
