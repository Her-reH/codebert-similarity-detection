def newman_prime(n):
    if n < 2:
        return 1
    a, b = 1, 1
    for _ in range(2, n + 1):
        a, b = b, 2 * b + a
    return b
