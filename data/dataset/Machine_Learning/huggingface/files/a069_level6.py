def is_difference_of_squares(num):
    """
    Check if a number can be expressed as the difference of two squares.
    :param num: The number to check
    :return: True if the number can be expressed as the difference of two squares, False otherwise
    """
    # A number can be expressed as the difference of two squares if it is not congruent to 2 modulo 4
    return num % 4 != 2
