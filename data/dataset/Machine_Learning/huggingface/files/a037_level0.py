def consecutive_pairs(lst: list) -> list[tuple]:
    """
    Iterate over all pairs of consecutive items in a given list.

    Parameters:
    lst (list): The input list of items.

    Returns:
    list[tuple]: A list of tuples, where each tuple contains a pair of consecutive items.
    """
    # Handle edge case: if the list is empty or has only one element, return an empty list
    if not lst or len(lst) < 2:
        return []

    # Use list comprehension to create pairs of consecutive items
    pairs = [(lst[i], lst[i + 1]) for i in range(len(lst) - 1)]

    return pairs


# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        [1, 2, 3, 4, 5],  # Normal case
        [],               # Empty list
        [10],             # Single element
        ["a", "b", "c"],  # List of strings
        [1.5, 2.5, 3.5],  # List of floats
    ]

    for test in test_cases:
        result = consecutive_pairs(test)
        print(f"Input: {test}")
        print(f"Consecutive pairs: {result}")
        print("---")
