def minimum(a, b):
    """
    Find the minimum of two numbers using a different approach.
    :param a: First number
    :param b: Second number
    :return: The smaller of the two numbers
    """
    return a if (a - b) < 0 else b
