def sequence(n):
    """
    Calculate the nth term in a recursive sequence.
    :param n: The term to calculate
    :return: The nth term in the sequence
    """
    if n <= 2:
        return 1
    else:
        prev_term = sequence(n - 1)
        return sequence(prev_term) + sequence(n - prev_term)
