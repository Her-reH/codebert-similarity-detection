def catalan_number(n: int) -> int:
    """
    Calculate the nth Catalan number using dynamic programming.

    Catalan numbers are a sequence of natural numbers that have applications in combinatorial mathematics.
    The nth Catalan number can be calculated using the formula:
    C(n) = sum(C(i) * C(n-1-i)) for i in range(0, n)

    Parameters:
    n (int): The index of the Catalan number to calculate.

    Returns:
    int: The nth Catalan number.

    Raises:
    ValueError: If n is negative.
    """
    # Handle edge case: negative input
    if n < 0:
        raise ValueError("Input must be a non-negative integer.")

    # Base case: C(0) = 1
    if n == 0:
        return 1

    # Initialize a list to store Catalan numbers up to n
    catalan = [0] * (n + 1)
    catalan[0] = 1  # C(0) = 1

    # Fill the catalan list using dynamic programming
    for i in range(1, n + 1):
        catalan[i] = 0
        for j in range(i):
            catalan[i] += catalan[j] * catalan[i - 1 - j]

    return catalan[n]


# Example usage and testing
if __name__ == "__main__":
    # Test cases
    test_cases = [0, 1, 2, 3, 4, 5, 10]
    for n in test_cases:
        print(f"Catalan number C({n}) = {catalan_number(n)}")

    # Edge case: negative input
    try:
        print(catalan_number(-1))
    except ValueError as e:
        print(f"Error: {e}")
