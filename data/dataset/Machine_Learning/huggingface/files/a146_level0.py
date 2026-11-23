def ncr_mod_p(n: int, r: int, p: int) -> int:
    """
    Compute the value of nCr % p efficiently.

    Parameters:
    n (int): Total number of elements.
    r (int): Number of elements to choose.
    p (int): Modulo value.

    Returns:
    int: The value of nCr % p.
    """
    # Edge cases
    if r > n:
        return 0
    if r == 0 or r == n:
        return 1
    if p == 0:
        raise ValueError("Modulo p cannot be zero.")
    if p == 1:
        return 0

    # Function to compute (a * b) % p efficiently
    def multiply_mod(a: int, b: int, p: int) -> int:
        return (a * b) % p

    # Initialize result
    result = 1

    # Compute nCr % p using the multiplicative formula
    for i in range(r):
        result = multiply_mod(result, n - i, p)
        result = multiply_mod(result, pow(i + 1, p - 2, p), p)  # Modular inverse

    return result

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        (5, 2, 13),  # 5C2 = 10, 10 % 13 = 10
        (10, 3, 17), # 10C3 = 120, 120 % 17 = 1
        (7, 7, 11),  # 7C7 = 1, 1 % 11 = 1
        (4, 5, 7),   # 4C5 = 0, 0 % 7 = 0
        (6, 2, 0),   # Invalid case (p = 0)
    ]

    for n, r, p in test_cases:
        try:
            result = ncr_mod_p(n, r, p)
            print(f"nCr % p for n={n}, r={r}, p={p} is {result}")
        except ValueError as e:
            print(f"Error for n={n}, r={r}, p={p}: {e}")
