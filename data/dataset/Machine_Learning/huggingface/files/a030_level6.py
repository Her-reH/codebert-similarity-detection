def find_min_index(test_list):
    """
    Find the index of the minimum value in a list of tuples.
    :param test_list: List of tuples where each tuple contains an index and a value
    :return: The index of the tuple with the minimum value
    """
    min_value = float('inf')
    min_index = None
    for idx, val in test_list:
        if val < min_value:
            min_value = val
            min_index = idx
    return min_index
