def find_dissimilar(test_tup1, test_tup2):
    # Convert tuples to sets and find the symmetric difference
    symmetric_diff = set(test_tup1) ^ set(test_tup2)
    # Convert the result back to a tuple
    dissimilar_elements = tuple(symmetric_diff)
    return dissimilar_elements
