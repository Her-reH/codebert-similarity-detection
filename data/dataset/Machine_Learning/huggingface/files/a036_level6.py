def Find_Min_Length(lst):
    """
    Find the minimum length of elements in a list.
    :param lst: List of elements (e.g., lists, strings, etc.)
    :return: The length of the shortest element in the list
    """
    if not lst:
        return 0  # Return 0 if the list is empty
    minLength = float('inf')  # Initialize with a large value
    for item in lst:
        if len(item) < minLength:
            minLength = len(item)
    return minLength
