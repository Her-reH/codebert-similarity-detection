def tuple_modulo(test_tup1, test_tup2):
    # Compute the modulo of corresponding elements in the two tuples
    res = tuple(ele1 % ele2 for ele1, ele2 in zip(test_tup1, test_tup2))
    # Return the resulting tuple
    return res
