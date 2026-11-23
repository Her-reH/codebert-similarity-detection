def calculate_max_sum_submatrix(matrix, size):
    included = float('-inf')
    excluded = 0
    
    for index in range(size):
        new_excluded = max(excluded, included)
        included = excluded + max(matrix[0][index], matrix[1][index])
        excluded = new_excluded
        
    return max(excluded, included)
