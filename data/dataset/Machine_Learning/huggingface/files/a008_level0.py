def max_sum_of_lists(list_of_lists: list[list[int]]) -> int:
    """
    Find the maximum sum of elements in a list of lists.

    Parameters:
    list_of_lists (list[list[int]]): A list containing lists of integers.

    Returns:
    int: The maximum sum of elements among the inner lists.
    """
    # Handle edge case: empty input
    if not list_of_lists:
        return 0

    # Calculate the sum of each inner list and find the maximum
    max_sum = max(sum(inner_list) for inner_list in list_of_lists)

    return max_sum

# Example usage and testing
if __name__ == "__main__":
    # Test cases
    test_cases = [
        [[1, 2, 3], [4, 5, 6], [7, 8, 9]],  # Normal case
        [[], [1, 2], [3, 4, 5]],            # One empty list
        [[-1, -2, -3], [-4, -5, -6]],       # Negative numbers
        [[10]],                             # Single list with one element
        []                                  # Empty list of lists
    ]

    for test in test_cases:
        result = max_sum_of_lists(test)
        print(f"Input: {test}")
        print(f"Maximum sum: {result}")
        print("---")
