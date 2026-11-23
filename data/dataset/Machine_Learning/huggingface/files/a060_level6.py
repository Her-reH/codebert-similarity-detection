def split_list(lst, step):
    """
    Splits a list into sublists with a specified step.
    :param lst: The list to split
    :param step: The step size for splitting
    :return: A list of sublists
    """
    result = []
    for i in range(step):
        sublist = []
        for j in range(i, len(lst), step):
            sublist.append(lst[j])
        result.append(sublist)
    return result
