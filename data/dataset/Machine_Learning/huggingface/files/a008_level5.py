def find_max_sum(matrix):
    max_sum = float('-inf')
    for row in matrix:
        current_sum = sum(row)
        if current_sum > max_sum:
            max_sum = current_sum
    return max_sum
