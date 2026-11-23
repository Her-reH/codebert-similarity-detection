def max_sum_rectangular_grid(grid, n):
    excl = 0
    incl = max(grid[0][0], grid[1][0])
    
    for i in range(1, n):
        new_excluded = max(excl, incl)
        excl = new_excluded
        incl = excl + max(grid[0][i], grid[1][i])
    
    return max(excl, incl)
