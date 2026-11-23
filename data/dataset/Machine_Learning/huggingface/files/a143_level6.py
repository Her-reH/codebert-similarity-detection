def first_Factorial_Divisible_Number(x):
    """
    Find the smallest number whose factorial is divisible by x.
    :param x: The number to check divisibility against
    :return: The smallest number whose factorial is divisible by x
    """
    def compute_factorial(n):
        if n == 0 or n == 1:
            return 1
        return n * compute_factorial(n - 1)

    i = 1
    while True:
        factorial = compute_factorial(i)
        if factorial % x == 0:
            return i
        i += 1
