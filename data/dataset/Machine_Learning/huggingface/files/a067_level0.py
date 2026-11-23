def sum_of_gp(a: float, r: float, n: int) -> float:
    """
    Calculate the sum of a geometric progression (GP) series.

    Parameters:
    a (float): The first term of the GP.
    r (float): The common ratio of the GP.
    n (int): The number of terms in the GP.

    Returns:
    float: The sum of the GP series.

    Raises:
    ValueError: If the number of terms `n` is less than 1 or if `r` is 1 (to avoid division by zero).
    """
    # Handle edge cases
    if n < 1:
        raise ValueError("Number of terms `n` must be at least 1.")
    if r == 1:
        # If the common ratio is 1, the GP is a constant series
        return a * n

    # Calculate the sum of the GP series using the formula:
    # S_n = a * (1 - r^n) / (1 - r)
    return a * (1 - r**n) / (1 - r)

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        (2, 3, 5),  # a=2, r=3, n=5
        (1, 0.5, 10),  # a=1, r=0.5, n=10
        (5, 1, 7),  # a=5, r=1, n=7 (constant series)
        (10, 2, 0),  # Invalid case: n < 1
    ]

    for a, r, n in test_cases:
        try:
            result = sum_of_gp(a, r, n)
            print(f"Sum of GP with a={a}, r={r}, n={n}: {result}")
        except ValueError as e:
            print(f"Error for a={a}, r={r}, n={n}: {e}")
