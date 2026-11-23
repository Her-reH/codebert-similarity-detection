def newman_conway(n: int) -> int | None:
    """
    Find the n-th number in the Newman-Conway sequence.

    Parameters:
    n (int): The position in the sequence (1-based indexing).

    Returns:
    int | None: The n-th number in the sequence, or None if n is invalid.
    """
    # Handle invalid input
    if n < 1:
        return None

    # Base cases
    if n == 1 or n == 2:
        return 1

    # Initialize a list to store sequence values
    dp = [0] * (n + 1)
    dp[1] = 1
    dp[2] = 1

    # Compute the sequence iteratively
    for i in range(3, n + 1):
        dp[i] = dp[dp[i - 1]] + dp[i - dp[i - 1]]

    return dp[n]

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        1,  # Expected: 1
        2,  # Expected: 1
        3,  # Expected: 2
        6,  # Expected: 4
        10, # Expected: 6
        15, # Expected: 8
        0,  # Invalid input
        -1  # Invalid input
    ]

    for n in test_cases:
        result = newman_conway(n)
        print(f"Input: {n}, Result: {result}")
