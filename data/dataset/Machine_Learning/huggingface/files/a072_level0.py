def access_elements_by_index(lst: list, indices: list) -> list:
    """
    Access multiple elements of specified indices from a given list.

    Parameters:
    lst (list): The input list from which elements are to be accessed.
    indices (list): A list of indices specifying which elements to access.

    Returns:
    list: A list of elements corresponding to the specified indices.

    Raises:
    ValueError: If any index is out of bounds for the given list.
    """
    # Handle edge case: empty list or empty indices
    if not lst or not indices:
        return []

    # Initialize an empty list to store the accessed elements
    result = []

    # Iterate through the indices and access the corresponding elements
    for index in indices:
        # Check if the index is within the bounds of the list
        if index < 0 or index >= len(lst):
            raise ValueError(f"Index {index} is out of bounds for the list.")
        result.append(lst[index])

    return result

# Example usage
if __name__ == "__main__":
    # Test cases
    test_list = [10, 20, 30, 40, 50]
    test_indices = [1, 3, 4]

    # Normal case
    print(access_elements_by_index(test_list, test_indices))  # Output: [20, 40, 50]

    # Edge case: empty list
    print(access_elements_by_index([], test_indices))  # Output: []

    # Edge case: empty indices
    print(access_elements_by_index(test_list, []))  # Output: []

    # Edge case: out-of-bounds index
    try:
        print(access_elements_by_index(test_list, [1, 5]))
    except ValueError as e:
        print(e)  # Output: Index 5 is out of bounds for the list.
