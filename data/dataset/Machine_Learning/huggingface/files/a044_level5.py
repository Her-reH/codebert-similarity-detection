ROWS = 3
COLS = 3

def minimum_expense(cost_matrix, num_rows, num_cols):
    total_expense = [[0 for _ in range(COLS)] for _ in range(ROWS)]
    total_expense[0][0] = cost_matrix[0][0]
    
    for row in range(1, num_rows + 1):
        total_expense[row][0] = total_expense[row - 1][0] + cost_matrix[row][0]
    
    for col in range(1, num_cols + 1):
        total_expense[0][col] = total_expense[0][col - 1] + cost_matrix[0][col]
    
    for row in range(1, num_rows + 1):
        for col in range(1, num_cols + 1):
            total_expense[row][col] = min(total_expense[row - 1][col], total_expense[row][col - 1], total_expense[row - 1][col - 1]) + cost_matrix[row][col]
    
    return total_expense[num_rows][num_cols]
