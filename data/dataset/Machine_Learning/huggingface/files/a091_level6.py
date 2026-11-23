def compute_gcd(a, b):
    """
    Compute the greatest common divisor (GCD) of two numbers using the Euclidean algorithm.
    :param a: First number
    :param b: Second number
    :return: GCD of a and b
    """
    while b != 0:
        a, b = b, a % b
    return a

def count_common_divisors(p, q):
    """
    Count the number of common divisors of two numbers.
    :param p: First number
    :param q: Second number
    :return: Number of common divisors
    """
    gcd = compute_gcd(p, q)
    count = 0
    for i in range(1, int(gcd**0.5) + 1):
        if gcd % i == 0:
            count += 2
            if i == gcd // i:
                count -= 1
    return count
