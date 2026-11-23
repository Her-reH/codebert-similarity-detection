def Diff(li1, li2):
    # Compute the difference between two lists
    # li1: First list
    # li2: Second list
    # Returns: A list of elements unique to each list
    return list(list(set(li1) - set(li2)) + list(set(li2) - set(li1)))
