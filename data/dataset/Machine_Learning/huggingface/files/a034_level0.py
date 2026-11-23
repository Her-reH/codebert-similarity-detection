def array_multiplication_remainder(arr: list, n: int) -> int:
    """
    Calculate the remainder of the multiplication of all elements in the array when divided by n.

    Parameters:
    arr (list): A list of integers.
    n (int): The divisor.

    Returns:
    int: The remainder of the multiplication of array elements divided by n.

    Raises:
    ValueError: If the array is empty or n is zero.
    """
    # Edge case: Handle empty array
    if not arr:
        raise ValueError("Array cannot be empty.")

    # Edge case: Handle division by zero
    if n == 0:
        raise ValueError("Divisor 'n' cannot be zero.")

    # Initialize the result as 1 (multiplicative identity)
    result = 1

    # Multiply all elements in the array
    for num in arr:
        result *= num

    # Return the remainder when divided by n
    return result % n


# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        ([2, 3, 4], 5),  # Normal case: (2 * 3 * 4) % 5 = 24 % 5 = 4
        ([1, 2, 3], 1),  # Edge case: (1 * 2 * 3) % 1 = 6 % 1 = 0
        ([10, 20], 7),   # Normal case: (10 * 20) % 7 = 200 % 7 = 4
        ([], 5),         # Edge case: Empty array (should raise ValueError)
        ([5, 6], 0),     # Edge case: Division by zero (should raise ValueError)
    ]

    for arr, n in test_cases:
        try:
            result = array_multiplication_remainder(arr, n)
            print(f"Array: {arr}, Divisor: {n}, Remainder: {result}")
        except ValueError as e:
            print(f"Array: {arr}, Divisor: {n}, Error: {e}")
