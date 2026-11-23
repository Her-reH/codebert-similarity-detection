def min_cost_path(cost_matrix, m, n):
    """
    Find the minimum cost path to reach cell (m, n) from (0, 0) in a given cost matrix.

    Parameters:
    cost_matrix (list of list of int): The cost matrix.
    m (int): The row index of the destination cell.
    n (int): The column index of the destination cell.

    Returns:
    int: The minimum cost to reach (m, n) from (0, 0).
    None: If the input is invalid.
    """
    # Edge case: Check if the cost matrix is empty or invalid
    if not cost_matrix or not cost_matrix[0]:
        return None

    rows = len(cost_matrix)
    cols = len(cost_matrix[0])

    # Edge case: Check if (m, n) is out of bounds
    if m >= rows or n >= cols:
        return None

    # Create a DP table to store the minimum cost to reach each cell
    dp = [[0] * cols for _ in range(rows)]

    # Initialize the starting cell
    dp[0][0] = cost_matrix[0][0]

    # Fill the first row: only horizontal movement is possible
    for j in range(1, cols):
        dp[0][j] = dp[0][j - 1] + cost_matrix[0][j]

    # Fill the first column: only vertical movement is possible
    for i in range(1, rows):
        dp[i][0] = dp[i - 1][0] + cost_matrix[i][0]

    # Fill the rest of the DP table
    for i in range(1, rows):
        for j in range(1, cols):
            dp[i][j] = min(dp[i - 1][j], dp[i][j - 1]) + cost_matrix[i][j]

    # Return the minimum cost to reach (m, n)
    return dp[m][n]


# Example usage
if __name__ == "__main__":
    cost_matrix = [
        [1, 2, 3],
        [4, 8, 2],
        [1, 5, 3]
    ]
    m, n = 2, 2  # Destination cell
    result = min_cost_path(cost_matrix, m, n)
    print(f"Minimum cost to reach ({m}, {n}): {result}")
