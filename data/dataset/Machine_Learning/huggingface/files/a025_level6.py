def filter_non_matching_tuples(list1, list2):
    """
    Filters out tuples from list1 that are present in list2.
    :param list1: The list of tuples to filter
    :param list2: The list of tuples to compare against
    :return: A list of tuples from list1 that are not in list2
    """
    result = []
    for item in list1:
        if item not in list2:
            result.append(item)
    return result
