def calculate_count(num):
    """
    Calculate the count using a different approach.
    :param num: The input number
    :return: The calculated count
    """
    if num == 1:
        return 1
    return 1 << (num - 2)  # Equivalent to 2^(num - 2) using bitwise shift
