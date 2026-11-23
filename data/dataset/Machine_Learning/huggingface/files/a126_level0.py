def sort_tuples(tuples_list: list, sort_key: int) -> list:
    """
    Sorts a list of tuples based on a specified index using a lambda function.

    Parameters:
    tuples_list (list): A list of tuples to be sorted.
    sort_key (int): The index of the tuple element to sort by.

    Returns:
    list: The sorted list of tuples.

    Example:
    >>> sort_tuples([(1, 3), (4, 1), (2, 2)], 1)
    [(4, 1), (2, 2), (1, 3)]
    """
    # Handle edge case: empty list
    if not tuples_list:
        return []

    # Sort the list using lambda as the key function
    # The lambda function extracts the element at the specified index (sort_key)
    sorted_list = sorted(tuples_list, key=lambda x: x[sort_key])

    return sorted_list

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        ([(1, 3), (4, 1), (2, 2)], 1),  # Sort by the second element
        ([("apple", 2), ("banana", 1), ("cherry", 3)], 1),  # Sort by the second element
        ([], 0),  # Empty list
        ([(5,), (3,), (1,)], 0),  # Single-element tuples
        ([(1, 2, 3), (4, 5, 6), (7, 8, 9)], 2),  # Sort by the third element
    ]

    for tuples_list, sort_key in test_cases:
        print(f"Input: {tuples_list}, Sort by index: {sort_key}")
        result = sort_tuples(tuples_list, sort_key)
        print(f"Sorted: {result}")
        print("---")
