def newman_prime(n):
    """
    Calculate the Newman-Shanks-Williams prime using an iterative approach.
    :param n: The index of the Newman-Shanks-Williams prime to calculate
    :return: The nth Newman-Shanks-Williams prime
    """
    if n == 0 or n == 1:
        return 1
    
    a, b = 1, 1
    for _ in range(2, n + 1):
        a, b = b, 2 * b + a
    return b
