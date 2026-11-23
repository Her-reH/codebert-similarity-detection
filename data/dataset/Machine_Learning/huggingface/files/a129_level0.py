def check_value_in_tuple(tup, k):
    """
    Check if the value k exists in the given tuple.
    
    Parameters:
    tup (tuple): The tuple to search in.
    k: The value to search for in the tuple.
    
    Returns:
    bool: True if k is found in tup, False otherwise.
    """
    
    # Check if the provided input is a tuple
    if not isinstance(tup, tuple):
        raise ValueError("The first argument must be a tuple.")
    
    # Use the 'in' operator to check for existence, which is efficient
    return k in tup


def main():
    # Example tuples to test the function
    test_tuple1 = (1, 2, 3, 4, 5)
    test_tuple2 = ('apple', 'banana', 'cherry')
    test_tuple3 = (True, False, None)

    # Test cases
    print(check_value_in_tuple(test_tuple1, 3))  # Expected output: True
    print(check_value_in_tuple(test_tuple1, 6))  # Expected output: False
    print(check_value_in_tuple(test_tuple2, 'banana'))  # Expected output: True
    print(check_value_in_tuple(test_tuple3, True))  # Expected output: True
    print(check_value_in_tuple(test_tuple3, 1))  # Expected output: False

    # Uncomment to see error handling
    # print(check_value_in_tuple([1, 2, 3], 2))  # Raises ValueError


if __name__ == "__main__":
    main()
