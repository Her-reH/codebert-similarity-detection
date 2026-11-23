def perrin_sum(n: int) -> int:
    """
    Calculate the sum of the first n Perrin numbers.

    The Perrin sequence is defined as:
    P(0) = 3, P(1) = 0, P(2) = 2
    P(n) = P(n-2) + P(n-3) for n > 2

    Parameters:
    n (int): The number of Perrin numbers to sum.

    Returns:
    int: The sum of the first n Perrin numbers.
    """
    # Handle edge cases: n <= 0
    if n <= 0:
        return 0

    # Initialize the first three Perrin numbers
    perrin = [3, 0, 2]

    # If n is less than or equal to 3, return the sum of the first n numbers
    if n <= 3:
        return sum(perrin[:n])

    # Calculate Perrin numbers up to the nth term and sum them
    for i in range(3, n):
        next_perrin = perrin[i - 2] + perrin[i - 3]
        perrin.append(next_perrin)

    return sum(perrin)

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        0,  # Edge case: n = 0
        1,  # Edge case: n = 1
        3,  # First 3 Perrin numbers
        5,  # First 5 Perrin numbers
        10  # First 10 Perrin numbers
    ]

    for n in test_cases:
        result = perrin_sum(n)
        print(f"Sum of first {n} Perrin numbers: {result}")
