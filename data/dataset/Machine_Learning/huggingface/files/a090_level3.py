def generate_matrix(n):
    # If n is less than or equal to 0, return an empty list
    if n <= 0:
        return []
    
    # Create an n x n matrix filled with zeros
    matrix = [row[:] for row in [[0] * n] * n]
    
    # Initialize starting and ending indices for rows and columns
    row_st = 0
    row_ed = n - 1
    col_st = 0
    col_ed = n - 1
    
    # Initialize the current value to be filled in the matrix
    current = 1
    
    # Loop to fill the matrix in a spiral order
    while True:
        # Break the loop if all elements are filled
        if current > n * n:
            break
        
        # Fill the top row from left to right
        for c in range(col_st, col_ed + 1):
            matrix[row_st][c] = current
            current += 1
        row_st += 1
        
        # Fill the right column from top to bottom
        for r in range(row_st, row_ed + 1):
            matrix[r][col_ed] = current
            current += 1
        col_ed -= 1
        
        # Fill the bottom row from right to left
        for c in range(col_ed, col_st - 1, -1):
            matrix[row_ed][c] = current
            current += 1
        row_ed -= 1
        
        # Fill the left column from bottom to top
        for r in range(row_ed, row_st - 1, -1):
            matrix[r][col_st] = current
            current += 1
        col_st += 1
    
    # Return the generated spiral matrix
    return matrix
