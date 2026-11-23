def extract_matching_elements(list1, list2, list3):
    """
    Extracts elements that are the same across all three lists at the same index.
    :param list1: First list of elements
    :param list2: Second list of elements
    :param list3: Third list of elements
    :return: List of matching elements
    """
    return [x for x, y, z in zip(list1, list2, list3) if x == y == z]
