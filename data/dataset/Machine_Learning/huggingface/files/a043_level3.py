def remove_similar_row(test_list):
    # This function removes duplicate rows from a list of lists
    # by converting each row to a sorted tuple of unique elements.
    # test_list: input list of lists
    # Returns: a set of unique rows
    res = set(sorted([tuple(sorted(set(sub))) for sub in test_list]))
    return res
