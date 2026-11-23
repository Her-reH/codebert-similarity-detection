from collections import Counter

def find_max_frequency_item(lst: list) -> any:
    """
    Find the item with the maximum frequency in a given list.

    Parameters:
    lst (list): A list of items (can contain any hashable types).

    Returns:
    any: The item with the highest frequency. If multiple items have the same frequency,
         returns the first one encountered. Returns None if the list is empty.
    """
    # Handle edge case: empty list
    if not lst:
        return None

    # Use Counter to count the frequency of each item in the list
    frequency_counter = Counter(lst)

    # Find the item with the maximum frequency
    # If multiple items have the same frequency, the first one encountered is returned
    max_frequency_item = max(frequency_counter, key=frequency_counter.get)

    return max_frequency_item

# Example usage and testing
if __name__ == "__main__":
    test_cases = [
        [1, 3, 2, 3, 4, 3, 2],  # Normal case
        ["apple", "banana", "apple", "orange", "banana", "banana"],  # Strings
        [],  # Empty list
        [42],  # Single element
        [1, 1, 2, 2, 3, 3],  # Multiple items with the same frequency
        [True, False, True, True, False]  # Boolean values
    ]

    for test in test_cases:
        result = find_max_frequency_item(test)
        print(f"Input: {test}")
        print(f"Item with maximum frequency: {result}")
        print("---")
