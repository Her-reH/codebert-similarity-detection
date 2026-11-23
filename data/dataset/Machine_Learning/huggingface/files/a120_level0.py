def recursive_list_sum(lst: list) -> int | float:
    """
    Recursively calculates the sum of all elements in a nested list.

    Parameters:
    lst (list): A list that may contain numbers or other nested lists.

    Returns:
    int | float: The sum of all numeric elements in the list.
    """
    total = 0  # Initialize the total sum

    for element in lst:
        if isinstance(element, list):  # If the element is a nested list
            total += recursive_list_sum(element)  # Recursively sum its elements
        elif isinstance(element, (int, float)):  # If the element is a number
            total += element  # Add it to the total
        else:
            # Ignore non-numeric elements (optional: raise an error if needed)
            pass

    return total


# Example usage and testing
if __name__ == "__main__":
    # Test cases
    test_cases = [
        [1, 2, 3],  # Simple flat list
        [1, [2, 3], 4],  # Nested list
        [[1, 2], [3, [4, 5]]],  # Deeply nested list
        [],  # Empty list
        [1, "hello", 3],  # List with non-numeric elements
        [1.5, [2.3, 3.7], 4.1],  # List with floating-point numbers
    ]

    for test in test_cases:
        result = recursive_list_sum(test)
        print(f"Input: {test}")
        print(f"Sum: {result}")
        print("---")
