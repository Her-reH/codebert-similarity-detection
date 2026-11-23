def create_spiral_matrix(size):
    if size <= 0:
        return []
    
    spiral_matrix = [[0 for _ in range(size)] for _ in range(size)]
    start_row, end_row = 0, size - 1
    start_col, end_col = 0, size - 1
    value = 1
    
    while value <= size * size:
        for col in range(start_col, end_col + 1):
            spiral_matrix[start_row][col] = value
            value += 1
        start_row += 1
        
        for row in range(start_row, end_row + 1):
            spiral_matrix[row][end_col] = value
            value += 1
        end_col -= 1
        
        for col in range(end_col, start_col - 1, -1):
            spiral_matrix[end_row][col] = value
            value += 1
        end_row -= 1
        
        for row in range(end_row, start_row - 1, -1):
            spiral_matrix[row][start_col] = value
            value += 1
        start_col += 1
    
    return spiral_matrix
