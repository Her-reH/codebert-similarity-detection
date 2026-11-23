def newman_prime(n):
    # Check if n is 0 or 1, which are base cases
    if n == 0 or n == 1:
        # Return 1 for base cases
        return 1
    # Recursively compute the Newman prime sequence
    return 2 * newman_prime(n - 1) + newman_prime(n - 2)
