def Diff(li1, li2):
    """
    Calculate the difference between two lists.
    :param li1: First list
    :param li2: Second list
    :return: List of elements that are in either li1 or li2 but not in both
    """
    diff = []
    for item in li1:
        if item not in li2:
            diff.append(item)
    for item in li2:
        if item not in li1:
            diff.append(item)
    return diff
