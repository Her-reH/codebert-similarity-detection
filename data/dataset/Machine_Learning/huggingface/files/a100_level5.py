def rectangular_grid_max_sum(grid, size):
    included = max(grid[0][0], grid[1][0])
    excluded = 0
    index = 1
    while index < size:
        new_excluded = max(excluded, included)
        included = excluded + max(grid[0][index], grid[1][index])
        excluded = new_excluded
        index += 1
    return max(excluded, included)
