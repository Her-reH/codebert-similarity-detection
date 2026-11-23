def max_sum_no_adjacent(grid):
    """
    Find the maximum sum such that no two chosen numbers are adjacent in a 2 x n grid.

    Parameters:
    grid (list of list of int): A 2 x n grid of integers.

    Returns:
    int: The maximum sum.
    """
    # Handle edge case: empty grid
    if not grid or not grid[0]:
        return 0

    n = len(grid[0])  # Number of columns

    # Initialize DP table
    dp = [[0] * 2 for _ in range(n)]

    # Base case: first column
    dp[0][0] = grid[0][0]  # Include first row
    dp[0][1] = grid[1][0]  # Include second row

    # Fill the DP table
    for i in range(1, n):
        # If we include the first row in column i, we cannot include the second row in column i-1
        dp[i][0] = grid[0][i] + max(dp[i - 1][1], dp[i - 1][0] if i - 2 >= 0 else 0)
        # If we include the second row in column i, we cannot include the first row in column i-1
        dp[i][1] = grid[1][i] + max(dp[i - 1][0], dp[i - 1][1] if i - 2 >= 0 else 0)

    # The result is the maximum value in the last column
    return max(dp[-1][0], dp[-1][1])


# Test cases
if __name__ == "__main__":
    # Test case 1: Normal grid
    grid1 = [
        [1, 2, 3, 4],
        [2, 3, 4, 5]
    ]
    print("Test Case 1:", max_sum_no_adjacent(grid1))  # Expected: 10

    # Test case 2: Single column
    grid2 = [
        [5],
        [6]
    ]
    print("Test Case 2:", max_sum_no_adjacent(grid2))  # Expected: 6

    # Test case 3: All zeros
    grid3 = [
        [0, 0, 0],
        [0, 0, 0]
    ]
    print("Test Case 3:", max_sum_no_adjacent(grid3))  # Expected: 0

    # Test case 4: Negative numbers
    grid4 = [
        [-1, -2, -3],
        [-4, -5, -6]
    ]
    print("Test Case 4:", max_sum_no_adjacent(grid4))  # Expected: -1
