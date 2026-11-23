def filter_even_numbers(numbers: list) -> list:
    """
    Filters even numbers from a list using a lambda function.

    Parameters:
    numbers (list): A list of integers.

    Returns:
    list: A list containing only the even numbers from the input list.
    """
    # Handle edge case: if the input is not a list or is empty
    if not isinstance(numbers, list) or not numbers:
        return []

    # Use the filter function with a lambda to check for even numbers
    # The lambda function returns True if the number is even (num % 2 == 0)
    even_numbers = list(filter(lambda num: num % 2 == 0, numbers))

    return even_numbers

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        [1, 2, 3, 4, 5, 6],  # Normal case
        [],                  # Empty list
        [1, 3, 5, 7],        # No even numbers
        [2, 4, 6, 8],        # All even numbers
        [0],                 # Single even number (0)
        [1.5, 2.5, 3.5],     # Non-integer values (will be ignored)
        "not a list"         # Invalid input
    ]

    for test in test_cases:
        result = filter_even_numbers(test)
        print(f"Input: {test}")
        print(f"Filtered even numbers: {result}")
        print("---")
