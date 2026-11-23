def is_consecutive_sequence(lst):
    """
    Check if the list contains consecutive integers.
    :param lst: The list of integers to check
    :return: True if the list contains consecutive integers, False otherwise
    """
    if not lst:
        return False
    unique_elements = set(lst)
    if len(unique_elements) != len(lst):
        return False
    min_val = min(unique_elements)
    max_val = max(unique_elements)
    return max_val - min_val + 1 == len(lst)
