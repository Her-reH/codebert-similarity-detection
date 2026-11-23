def find_tuple_size(input_tuple: tuple) -> int:
    """
    Calculate the size (number of elements) of the given tuple.

    Parameters:
    input_tuple (tuple): The tuple whose size needs to be determined.

    Returns:
    int: The number of elements in the tuple.
    """
    # Use the built-in len() function to determine the size of the tuple
    return len(input_tuple)

# Example usage
if __name__ == "__main__":
    # Test cases to verify the function
    test_cases = [
        (1, 2, 3),          # Tuple with multiple elements
        (),                 # Empty tuple
        ("a",),             # Single-element tuple
        (1, "b", 3.5, True) # Tuple with mixed data types
    ]

    for test in test_cases:
        size = find_tuple_size(test)
        print(f"Input Tuple: {test}")
        print(f"Size of Tuple: {size}")
        print("---")
