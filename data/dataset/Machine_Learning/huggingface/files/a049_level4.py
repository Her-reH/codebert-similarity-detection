def float_to_tuple(test_str):
    # Split the string into a list of strings
    split_str = test_str.split(', ')
    # Convert the list of strings to a list of floats
    float_list = map(float, split_str)
    # Convert the list of floats to a tuple
    res = tuple(float_list)
    return res
