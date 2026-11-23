def replace_duplicates(tup, custom_value="DUPLICATE"):
    """
    Replace duplicate elements in a tuple with a custom value.

    Parameters:
    tup (tuple): The input tuple.
    custom_value (any): The value to replace duplicates with. Default is "DUPLICATE".

    Returns:
    tuple: A new tuple with duplicates replaced.
    """
    # Handle empty tuple
    if not tup:
        return tup

    # Track seen elements and their counts
    seen = {}
    result = []

    for element in tup:
        if element in seen:
            # If element is a duplicate, replace it with custom_value
            result.append(custom_value)
        else:
            # If element is unique, add it to the result
            result.append(element)
            seen[element] = 1  # Mark element as seen

    return tuple(result)

# Example usage
if __name__ == "__main__":
    test_cases = [
        (1, 2, 3, 2, 4, 1),  # Normal case
        (),                  # Empty tuple
        (1, 1, 1, 1),        # All elements are the same
        (1, 2, 3, 4),        # No duplicates
        ("a", "b", "a", "c") # Mixed data types
    ]

    for test in test_cases:
        result = replace_duplicates(test)
        print(f"Input: {test}")
        print(f"Output: {result}")
        print("---")
