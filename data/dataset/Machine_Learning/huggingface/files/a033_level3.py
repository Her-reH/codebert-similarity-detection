def max_sum(tri, n):
    # Check if the triangle has more than one row
    if n > 1:
        # Update the second row by adding the top element
        tri[1][1] = tri[1][1] + tri[0][0]
        tri[1][0] = tri[1][0] + tri[0][0]
    
    # Iterate through the remaining rows
    for i in range(2, n):
        # Update the first and last elements of the current row
        tri[i][0] = tri[i][0] + tri[i - 1][0]
        tri[i][i] = tri[i][i] + tri[i - 1][i - 1]
        
        # Update the middle elements of the current row
        for j in range(1, i):
            # Choose the maximum sum path for each element
            if tri[i][j] + tri[i - 1][j - 1] >= tri[i][j] + tri[i - 1][j]:
                tri[i][j] = tri[i][j] + tri[i - 1][j - 1]
            else:
                tri[i][j] = tri[i][j] + tri[i - 1][j]
    
    # Return the maximum value from the last row
    return max(tri[n - 1])
