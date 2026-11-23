def clear_tuple(t):
    """
    Clears the values of the given tuple by returning an empty tuple.

    Parameters:
    t (tuple): The tuple to be cleared.

    Returns:
    tuple: An empty tuple.
    """
    # Check if the input is a tuple
    if not isinstance(t, tuple):
        raise TypeError("Input must be a tuple.")
    
    # Return an empty tuple
    return ()

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        (1, 2, 3),          # Normal tuple
        (),                 # Empty tuple
        ("a", "b", "c"),    # Tuple with strings
        (1,),               # Single-element tuple
        [1, 2, 3],          # Non-tuple input (list)
        42                  # Non-tuple input (integer)
    ]

    for test in test_cases:
        try:
            result = clear_tuple(test)
            print(f"Input: {test}")
            print(f"Cleared tuple: {result}")
        except TypeError as e:
            print(f"Input: {test}")
            print(f"Error: {e}")
        print("---")
