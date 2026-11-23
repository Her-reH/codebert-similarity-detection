def entringer_number(n: int, k: int) -> int:
    """
    Compute the Entringer number e(n, k) using dynamic programming.

    Parameters:
    n (int): The row index in the Entringer number triangle.
    k (int): The column index in the Entringer number triangle.

    Returns:
    int: The value of the Entringer number e(n, k).

    Raises:
    ValueError: If k > n or n < 0 or k < 0.
    """
    # Validate inputs
    if n < 0 or k < 0:
        raise ValueError("n and k must be non-negative integers.")
    if k > n:
        raise ValueError("k must be less than or equal to n.")

    # Initialize a 2D table to store intermediate results
    dp = [[0] * (n + 1) for _ in range(n + 1)]

    # Base case: e(0, 0) = 1
    dp[0][0] = 1

    # Fill the table using the recursive formula
    for i in range(1, n + 1):
        dp[i][0] = 0  # e(i, 0) = 0 for i > 0
        for j in range(1, i + 1):
            dp[i][j] = dp[i][j - 1] + dp[i - 1][i - j]

    return dp[n][k]


# Test cases
if __name__ == "__main__":
    # Example 1: e(3, 1) = 1
    print(entringer_number(3, 1))  # Output: 1

    # Example 2: e(4, 2) = 4
    print(entringer_number(4, 2))  # Output: 4

    # Example 3: e(5, 3) = 14
    print(entringer_number(5, 3))  # Output: 14

    # Edge case: e(0, 0) = 1
    print(entringer_number(0, 0))  # Output: 1

    # Edge case: e(3, 0) = 0
    print(entringer_number(3, 0))  # Output: 0

    # Invalid case: k > n
    try:
        print(entringer_number(2, 3))
    except ValueError as e:
        print(e)  # Output: k must be less than or equal to n.
