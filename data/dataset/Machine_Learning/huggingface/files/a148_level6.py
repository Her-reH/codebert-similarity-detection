def count_factors(num):
    """
    Count the number of factors of a given number.
    :param num: The number to count factors for
    :return: The count of factors
    """
    factor_count = 0
    for i in range(1, int(num**0.5) + 1):
        if num % i == 0:
            factor_count += 1
            if i != num // i:
                factor_count += 1
    return factor_count
