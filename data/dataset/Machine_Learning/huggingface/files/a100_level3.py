def max_sum_rectangular_grid(grid, n):
    # This function computes the maximum sum from a rectangular grid
    # grid: a list of lists representing the grid
    # n: the number of columns in the grid
    included = max(grid[0][0], grid[1][0])  # Start by taking the maximum from the first column
    excluded = 0  # Initialize excluded sum to zero
    for i in range(1, n):
        # Update the excluded sum with the previous include value
        new_excluded = max(excluded, included)
        included = excluded + max(grid[0][i], grid[1][i])  # Update the included sum
        excluded = new_excluded  # Set the excluded sum for the next iteration
    # Return the greater value between included and excluded sums
    return max(excluded, included)
