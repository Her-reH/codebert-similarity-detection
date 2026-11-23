def last_digit_fact(n):
    """
    Calculate the last digit of the factorial of a number.
    :param n: The number to calculate the factorial for
    :return: The last digit of the factorial of n
    """
    if n == 0:
        return 1
    elif n <= 4:
        return [1, 1, 2, 6, 4][n]
    else:
        return 0
