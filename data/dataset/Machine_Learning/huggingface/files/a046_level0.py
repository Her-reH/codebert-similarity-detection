import bisect

def find_left_insertion_point(arr, value):
    """
    Find the left insertion point for a specified value in a sorted list.

    Parameters:
    arr (list): A sorted list of elements.
    value: The value to find the insertion point for.

    Returns:
    int: The index where the value should be inserted to maintain sorted order.
    """
    # Use bisect_left to find the leftmost insertion point
    return bisect.bisect_left(arr, value)

# Example usage
if __name__ == "__main__":
    test_cases = [
        ([1, 3, 5, 7], 4),  # Insert in the middle
        ([1, 2, 2, 2, 3], 2),  # Insert at the first occurrence of duplicates
        ([], 5),  # Empty list
        ([1, 3, 5, 7], 0),  # Insert at the beginning
        ([1, 3, 5, 7], 8),  # Insert at the end
    ]

    for arr, value in test_cases:
        index = find_left_insertion_point(arr, value)
        print(f"List: {arr}, Value: {value}, Insertion Index: {index}")
