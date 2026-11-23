def add_pairwise(test_tup):
    # Create a new tuple by adding pairwise elements
    pairwise_sum = tuple(map(lambda x, y: x + y, test_tup, test_tup[1:]))
    return pairwise_sum
