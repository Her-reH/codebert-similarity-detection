def modulo_tuples(tuple1: tuple, tuple2: tuple) -> tuple:
    """
    Perform the modulo operation on corresponding elements of two tuples.

    Parameters:
    tuple1 (tuple): The first tuple of integers.
    tuple2 (tuple): The second tuple of integers.

    Returns:
    tuple: A tuple containing the result of the modulo operation for each pair of elements.

    Raises:
    ValueError: If the tuples are of different lengths or if any element in tuple2 is zero.
    """
    # Check if the tuples are of the same length
    if len(tuple1) != len(tuple2):
        raise ValueError("Tuples must be of the same length.")

    # Check if any element in tuple2 is zero (to avoid division by zero)
    if 0 in tuple2:
        raise ValueError("Elements in the second tuple cannot be zero.")

    # Perform the modulo operation on corresponding elements
    result = tuple(t1 % t2 for t1, t2 in zip(tuple1, tuple2))

    return result


# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        ((10, 20, 30), (3, 5, 7)),  # Normal case
        ((15, 25, 35), (4, 5, 6)),  # Another normal case
        ((10, 20), (3, 5)),         # Smaller tuples
        ((10, 20, 30), (3, 0, 7)),  # Edge case: zero in tuple2
        ((10, 20), (3, 5, 7)),      # Edge case: tuples of different lengths
    ]

    for t1, t2 in test_cases:
        try:
            result = modulo_tuples(t1, t2)
            print(f"Input: {t1}, {t2}")
            print(f"Result: {result}")
        except ValueError as e:
            print(f"Input: {t1}, {t2}")
            print(f"Error: {e}")
        print("---")
