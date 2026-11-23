def count_unique_lists(list_of_lists: list) -> int:
    """
    Count the number of unique lists within a list of lists.

    Parameters:
    list_of_lists (list): A list containing lists (or other elements).

    Returns:
    int: The number of unique lists in the input list.
    """
    # Handle edge case: empty input
    if not list_of_lists:
        return 0

    # Use a set to store unique lists. Since lists are mutable and unhashable,
    # we convert each list to a tuple (which is hashable) before adding to the set.
    unique_lists = set()

    for item in list_of_lists:
        # Only process items that are lists
        if isinstance(item, list):
            # Convert the list to a tuple to make it hashable
            unique_lists.add(tuple(item))

    # The number of unique lists is the size of the set
    return len(unique_lists)

# Example usage
if __name__ == "__main__":
    test_cases = [
        [[1, 2], [3, 4], [1, 2]],  # Duplicate lists
        [[], [1], [1], [2]],       # Empty list and duplicates
        [[1, 2], [2, 1]],          # Lists with same elements but different order
        ["not a list", [1, 2]],    # Mixed types
        [],                        # Empty input
        [[1, 2], [1, 2], [1, 2]],  # All lists are the same
        [[1], [2], [3]]            # All lists are unique
    ]

    for test in test_cases:
        result = count_unique_lists(test)
        print(f"Input: {test}")
        print(f"Number of unique lists: {result}")
        print("---")
