def count_element_in_list(lst, target):
    """
    Count occurrences of target in sublists of lst.
    :param lst: List of lists to search in
    :param target: Element to count
    :return: Number of sublists containing the target
    """
    return sum(1 for sublist in lst if target in sublist)
