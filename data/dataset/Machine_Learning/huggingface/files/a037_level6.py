def pair_wise(lst):
    """
    Generate pairs of consecutive elements from the list.
    :param lst: The input list
    :return: A list of tuples containing consecutive pairs
    """
    return list(zip(lst, lst[1:]))
