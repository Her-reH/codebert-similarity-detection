def compute_bell_number(num):
    bell_matrix = [[0 for row in range(num + 1)] for col in range(num + 1)]
    bell_matrix[0][0] = 1
    for row in range(1, num + 1):
        bell_matrix[row][0] = bell_matrix[row - 1][row - 1]
        for col in range(1, row + 1):
            bell_matrix[row][col] = bell_matrix[row - 1][col - 1] + bell_matrix[row][col - 1]
    return bell_matrix[num][0]
