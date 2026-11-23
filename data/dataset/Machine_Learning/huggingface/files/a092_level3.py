def check_valid(test_tup):
    # This function checks if all elements in the tuple are truthy.
    # It returns True if all elements are valid, otherwise False.
    res = not any(map(lambda ele: not ele, test_tup))
    return res
