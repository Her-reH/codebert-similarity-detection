def max_sum(triangle, size):
    if size > 1:
        triangle[1][0] += triangle[0][0]
        triangle[1][1] += triangle[0][0]
    
    for row in range(2, size):
        triangle[row][0] += triangle[row - 1][0]
        triangle[row][row] += triangle[row - 1][row - 1]
        
        for col in range(1, row):
            left_parent = triangle[row][col] + triangle[row - 1][col - 1]
            right_parent = triangle[row][col] + triangle[row - 1][col]
            triangle[row][col] = max(left_parent, right_parent)
    
    return max(triangle[size - 1])
