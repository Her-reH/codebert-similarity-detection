def insert_string_at_beginning(items: list, prefix: str) -> list:
    """
    Inserts a given string at the beginning of all items in a list.

    Parameters:
    items (list): A list of items (can be strings, numbers, or other types).
    prefix (str): The string to insert at the beginning of each item.

    Returns:
    list: A new list with the prefix added to each item.
    """
    # Handle edge case: if the list is empty, return an empty list
    if not items:
        return []

    # Use a list comprehension to prepend the prefix to each item
    # Convert each item to a string to ensure compatibility with the prefix
    return [f"{prefix}{item}" for item in items]

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        ([1, 2, 3], "Number_"),  # List of numbers
        (["apple", "banana", "cherry"], "Fruit_"),  # List of strings
        ([], "Prefix_"),  # Empty list
        ([True, False], "Bool_"),  # List of booleans
        ([3.14, 2.71], "Pi_")  # List of floats
    ]

    for items, prefix in test_cases:
        result = insert_string_at_beginning(items, prefix)
        print(f"Input: {items}, Prefix: '{prefix}'")
        print(f"Output: {result}")
        print("---")
