def remove_column(nested_list: list, column_index: int) -> list:
    """
    Remove a specified column from a given nested list.

    Parameters:
    nested_list (list): A 2D list (nested list) from which the column will be removed.
    column_index (int): The index of the column to remove.

    Returns:
    list: A new nested list with the specified column removed.

    Raises:
    ValueError: If the column_index is out of bounds or the nested_list is empty.
    """
    # Edge case: Check if the nested list is empty
    if not nested_list:
        raise ValueError("The nested list is empty.")

    # Edge case: Check if the column_index is valid
    num_columns = len(nested_list[0])
    if column_index < 0 or column_index >= num_columns:
        raise ValueError(f"Column index {column_index} is out of bounds.")

    # Create a new nested list with the specified column removed
    new_list = []
    for row in nested_list:
        # Use list slicing to exclude the column at column_index
        new_row = row[:column_index] + row[column_index + 1:]
        new_list.append(new_row)

    return new_list


# Example usage and testing
if __name__ == "__main__":
    # Test cases
    test_list = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]

    # Test 1: Remove the middle column
    print("Original List:")
    for row in test_list:
        print(row)
    print("\nAfter removing column 1:")
    result = remove_column(test_list, 1)
    for row in result:
        print(row)

    # Test 2: Remove the first column
    print("\nAfter removing column 0:")
    result = remove_column(test_list, 0)
    for row in result:
        print(row)

    # Test 3: Remove the last column
    print("\nAfter removing column 2:")
    result = remove_column(test_list, 2)
    for row in result:
        print(row)

    # Test 4: Edge case - empty list
    try:
        remove_column([], 0)
    except ValueError as e:
        print(f"\nError: {e}")

    # Test 5: Edge case - invalid column index
    try:
        remove_column(test_list, 3)
    except ValueError as e:
        print(f"\nError: {e}")
