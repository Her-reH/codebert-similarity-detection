def extract_symmetric(test_list):
    # Find pairs where both (a, b) and (b, a) exist in the list
    temp = set(test_list) & {(b, a) for a, b in test_list}
    # Filter pairs to ensure a < b to avoid duplicates
    res = {(a, b) for a, b in temp if a < b}
    # Return the resulting set of symmetric pairs
    return res
