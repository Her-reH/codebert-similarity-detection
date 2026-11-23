def check_arrays_equal(array_a, array_b):
    """
    Check if two arrays are equal by comparing their sorted versions.
    :param array_a: First array to compare
    :param array_b: Second array to compare
    :return: True if arrays are equal, False otherwise
    """
    if len(array_a) != len(array_b):
        return False
    sorted_a = sorted(array_a)
    sorted_b = sorted(array_b)
    return all(x == y for x, y in zip(sorted_a, sorted_b))
