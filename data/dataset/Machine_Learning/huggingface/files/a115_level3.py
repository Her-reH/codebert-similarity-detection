def find_dissimilar(test_tup1, test_tup2):
    # Compute the symmetric difference between the two tuples
    # This gives elements that are in either of the tuples but not in both
    res = tuple(set(test_tup1) ^ set(test_tup2))
    # Return the result as a tuple
    return res
