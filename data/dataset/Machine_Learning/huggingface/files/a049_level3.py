def float_to_tuple(test_str):
    # Convert the input string into a tuple of floating-point numbers
    res = tuple(map(float, test_str.split(', ')))
    # Return the resulting tuple
    return (res)
