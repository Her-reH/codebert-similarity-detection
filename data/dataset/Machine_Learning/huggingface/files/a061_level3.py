def add_pairwise(test_tup):
    # Create a tuple by adding adjacent elements in the input tuple
    res = tuple(i + j for i, j in zip(test_tup, test_tup[1:]))
    # Return the resulting tuple
    return res
