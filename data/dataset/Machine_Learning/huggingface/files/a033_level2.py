def find_max_total(pyramid, size):  
    if size > 1:  
        pyramid[1][1] = pyramid[1][1] + pyramid[0][0]  
        pyramid[1][0] = pyramid[1][0] + pyramid[0][0]  
    for row in range(2, size):  
        pyramid[row][0] = pyramid[row][0] + pyramid[row - 1][0]  
        pyramid[row][row] = pyramid[row][row] + pyramid[row - 1][row - 1]  
        for col in range(1, row):  
            if pyramid[row][col] + pyramid[row - 1][col - 1] >= pyramid[row][col] + pyramid[row - 1][col]:  
                pyramid[row][col] = pyramid[row][col] + pyramid[row - 1][col - 1]  
            else:  
                pyramid[row][col] = pyramid[row][col] + pyramid[row - 1][col]  
    return max(pyramid[size - 1])
