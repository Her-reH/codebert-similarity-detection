def find_symmetric_pairs(pairs):
    """
    Find symmetric pairs in a list of tuples.
    :param pairs: List of tuples to check for symmetry
    :return: Set of symmetric pairs
    """
    symmetric_pairs = set()
    for (a, b) in pairs:
        if (b, a) in pairs and (a, b) not in symmetric_pairs and (b, a) not in symmetric_pairs:
            symmetric_pairs.add((a, b))
    return symmetric_pairs
