def is_second_tuple_smaller(tuple1: tuple, tuple2: tuple) -> bool:
    """
    Check if each element of the second tuple is smaller than its corresponding index in the first tuple.

    Parameters:
    tuple1 (tuple): The first tuple of numbers.
    tuple2 (tuple): The second tuple of numbers.

    Returns:
    bool: True if all elements in tuple2 are smaller than their corresponding elements in tuple1, False otherwise.
    """
    # Edge case: If the tuples are of different lengths, they cannot be compared directly
    if len(tuple1) != len(tuple2):
        raise ValueError("Tuples must be of the same length.")

    # Iterate through both tuples and compare corresponding elements
    for i in range(len(tuple1)):
        if tuple2[i] >= tuple1[i]:
            return False  # If any element in tuple2 is not smaller, return False

    return True  # All elements in tuple2 are smaller than their corresponding elements in tuple1


# Test cases
if __name__ == "__main__":
    # Test case 1: Normal case where tuple2 elements are smaller
    tuple1 = (10, 20, 30)
    tuple2 = (5, 15, 25)
    print(f"Test case 1: {is_second_tuple_smaller(tuple1, tuple2)}")  # Expected: True

    # Test case 2: Case where tuple2 elements are not smaller
    tuple1 = (10, 20, 30)
    tuple2 = (5, 25, 25)
    print(f"Test case 2: {is_second_tuple_smaller(tuple1, tuple2)}")  # Expected: False

    # Test case 3: Tuples of different lengths (should raise an error)
    tuple1 = (10, 20, 30)
    tuple2 = (5, 15)
    try:
        print(f"Test case 3: {is_second_tuple_smaller(tuple1, tuple2)}")
    except ValueError as e:
        print(f"Test case 3: {e}")  # Expected: Tuples must be of the same length.

    # Test case 4: Empty tuples
    tuple1 = ()
    tuple2 = ()
    print(f"Test case 4: {is_second_tuple_smaller(tuple1, tuple2)}")  # Expected: True

    # Test case 5: Single-element tuples
    tuple1 = (10,)
    tuple2 = (5,)
    print(f"Test case 5: {is_second_tuple_smaller(tuple1, tuple2)}")  # Expected: True
