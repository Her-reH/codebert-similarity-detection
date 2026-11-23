def ncr_modp(n, r, p):
    """
    Calculate the binomial coefficient C(n, r) modulo p using a different approach.
    :param n: Total number of items
    :param r: Number of items to choose
    :param p: Modulo value
    :return: C(n, r) % p
    """
    def power(x, y, mod):
        """Helper function to compute (x^y) % mod efficiently."""
        result = 1
        x = x % mod
        while y > 0:
            if y % 2 == 1:
                result = (result * x) % mod
            x = (x * x) % mod
            y = y // 2
        return result

    def inv_mod(x, mod):
        """Helper function to compute the modular inverse of x modulo mod."""
        return power(x, mod - 2, mod)

    if r > n:
        return 0
    if r == 0 or r == n:
        return 1
    numerator = 1
    denominator = 1
    for i in range(r):
        numerator = (numerator * (n - i)) % p
        denominator = (denominator * (i + 1)) % p
    return (numerator * inv_mod(denominator, p)) % p
