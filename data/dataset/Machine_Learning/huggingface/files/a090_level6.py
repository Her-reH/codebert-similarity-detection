def create_spiral_matrix(size):
    if size <= 0:
        return []
    
    # Initialize an empty matrix
    matrix = [[0 for _ in range(size)] for _ in range(size)]
    
    # Define boundaries
    top, bottom = 0, size - 1
    left, right = 0, size - 1
    value = 1
    
    while top <= bottom and left <= right:
        # Fill the top row from left to right
        for i in range(left, right + 1):
            matrix[top][i] = value
            value += 1
        top += 1
        
        # Fill the right column from top to bottom
        for i in range(top, bottom + 1):
            matrix[i][right] = value
            value += 1
        right -= 1
        
        # Fill the bottom row from right to left
        if top <= bottom:
            for i in range(right, left - 1, -1):
                matrix[bottom][i] = value
                value += 1
            bottom -= 1
        
        # Fill the left column from bottom to top
        if left <= right:
            for i in range(bottom, top - 1, -1):
                matrix[i][left] = value
                value += 1
            left += 1
    
    return matrix
