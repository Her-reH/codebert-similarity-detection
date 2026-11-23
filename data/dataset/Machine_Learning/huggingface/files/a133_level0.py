def count_repeated_items(tup: tuple) -> dict:
    """
    Count the occurrences of repeated items in a tuple.

    Parameters:
    tup (tuple): The input tuple to analyze.

    Returns:
    dict: A dictionary where keys are the repeated items and values are their counts.
    """
    # Handle edge case: empty tuple
    if not tup:
        return {}

    # Use a dictionary to count occurrences of each item
    item_counts = {}
    for item in tup:
        if item in item_counts:
            item_counts[item] += 1
        else:
            item_counts[item] = 1

    # Filter out items that appear only once
    repeated_items = {item: count for item, count in item_counts.items() if count > 1}

    return repeated_items

# Example usage
if __name__ == "__main__":
    test_cases = [
        (1, 2, 3, 4, 5),          # No repeated items
        (1, 2, 2, 3, 3, 3),       # Repeated items
        ("a", "b", "a", "c", "b"),# Repeated strings
        (),                       # Empty tuple
        (1, 1, 1, 1),             # All items are the same
        (1, 2, 3, 2, 1, 3)        # Multiple repeated items
    ]

    for test in test_cases:
        result = count_repeated_items(test)
        print(f"Input: {test}")
        print(f"Repeated items: {result}")
        print("---")
