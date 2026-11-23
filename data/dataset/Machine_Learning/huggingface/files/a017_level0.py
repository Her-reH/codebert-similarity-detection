def remove_odd_numbers(numbers: list) -> list:
    """
    Remove odd numbers from a given list of integers.

    Parameters:
    numbers (list): A list of integers.

    Returns:
    list: A new list containing only the even numbers from the input list.
    """
    # Use list comprehension to filter out odd numbers
    # An even number is one where num % 2 == 0
    even_numbers = [num for num in numbers if num % 2 == 0]

    return even_numbers

# Example usage and testing
if __name__ == "__main__":
    # Test cases to verify the function
    test_cases = [
        [1, 2, 3, 4, 5],  # Mixed odd and even numbers
        [10, 20, 30],     # All even numbers
        [1, 3, 5],        # All odd numbers
        [],               # Empty list
        [0],              # Single even number
        [-2, -1, 0, 1, 2] # Negative and positive numbers
    ]

    for test in test_cases:
        result = remove_odd_numbers(test)
        print(f"Input: {test}")
        print(f"Result: {result}")
        print("---")
