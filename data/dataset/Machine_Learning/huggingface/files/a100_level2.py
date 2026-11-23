def maximum_sum_rectangular_grid(matrix, size):
    included = max(matrix[0][0], matrix[1][0])
    excluded = 0
    for index in range(1, size):
        excluded_new = max(excluded, included)
        included = excluded + max(matrix[0][index], matrix[1][index])
        excluded = excluded_new
    return max(excluded, included)
