def compare_tuples(tuple1, tuple2):
    """
    Check if all elements in tuple1 are greater than corresponding elements in tuple2.
    :param tuple1: First tuple to compare
    :param tuple2: Second tuple to compare
    :return: True if all elements in tuple1 are greater, False otherwise
    """
    for i in range(len(tuple1)):
        if tuple1[i] <= tuple2[i]:
            return False
    return True
