def calculate_odd_power_sum(n):
    """
    Calculate the sum of the fifth powers of the first n odd numbers.
    :param n: The number of odd terms to include in the sum
    :return: The sum of the fifth powers of the first n odd numbers
    """
    return sum((2 * i - 1) ** 5 for i in range(1, n + 1))
