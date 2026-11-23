def divide_first_even_odd(arr: list) -> float | None:
    """
    Find the division of the first even and first odd number in a given list.

    Parameters:
    arr (list): A list of integers.

    Returns:
    float | None: The result of dividing the first even by the first odd number, 
                  or None if either is not found.
    """
    # Initialize variables to store the first even and first odd numbers
    first_even = None
    first_odd = None

    # Iterate through the list to find the first even and first odd numbers
    for num in arr:
        if first_even is None and num % 2 == 0:  # Check for the first even number
            first_even = num
        if first_odd is None and num % 2 != 0:   # Check for the first odd number
            first_odd = num
        # Break early if both numbers are found
        if first_even is not None and first_odd is not None:
            break

    # Handle edge cases where either first_even or first_odd is not found
    if first_even is None or first_odd is None:
        return None

    # Perform the division and return the result
    return first_even / first_odd

# Example usage
if __name__ == "__main__":
    test_cases = [
        [1, 3, 5, 7, 9],       # No even number
        [2, 4, 6, 8, 10],      # No odd number
        [1, 2, 3, 4, 5],       # First even: 2, first odd: 1
        [10, 15, 20, 25],      # First even: 10, first odd: 15
        [],                    # Empty list
        [7, 9, 11, 13],        # No even number
        [2, 4, 6, 8],          # No odd number
        [3, 5, 7, 9, 2]        # First even: 2, first odd: 3
    ]

    for test in test_cases:
        result = divide_first_even_odd(test)
        print(f"Input: {test}")
        print(f"Result: {result}")
        print("---")
