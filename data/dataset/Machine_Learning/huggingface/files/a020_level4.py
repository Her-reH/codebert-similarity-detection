def tuple_modulo(test_tup1, test_tup2):
    # Create a zipped iterator of the two tuples
    zipped_pairs = zip(test_tup1, test_tup2)
    # Calculate the modulo for each pair and store in a tuple
    res = tuple(ele2 % ele1 for ele1, ele2 in zipped_pairs)
    # Return the resulting tuple
    return res
