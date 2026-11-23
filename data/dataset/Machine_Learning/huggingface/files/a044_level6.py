def compute_minimum_cost(expense_matrix, height, width):
    # Initialize a 2D list to store the minimum costs
    min_cost_array = [[0 for _ in range(width)] for _ in range(height)]
    min_cost_array[0][0] = expense_matrix[0][0]

    # Calculate the minimum cost for the first column
    for row in range(1, height + 1):
        min_cost_array[row][0] = min_cost_array[row - 1][0] + expense_matrix[row][0]

    # Calculate the minimum cost for the first row
    for col in range(1, width + 1):
        min_cost_array[0][col] = min_cost_array[0][col - 1] + expense_matrix[0][col]

    # Calculate the minimum cost for the rest of the matrix
    for row in range(1, height + 1):
        for col in range(1, width + 1):
            min_cost_array[row][col] = min(min_cost_array[row - 1][col - 1],
                                            min_cost_array[row - 1][col],
                                            min_cost_array[row][col - 1]) + expense_matrix[row][col]

    return min_cost_array[height][width]
