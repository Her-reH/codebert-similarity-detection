def bell_number(n):
    # Initialize a 2D list with zeros
    bell = [[0 for j in range(n+1)] for i in range(n+1)]
    
    # Set the base case
    bell[0][0] = 1
    
    # Compute Bell numbers
    for row in range(1, n+1):
        # Set the first element of the current row
        bell[row][0] = bell[row-1][row-1]
        
        # Compute the rest of the elements in the row
        for col in range(1, row+1):
            bell[row][col] = bell[row-1][col-1] + bell[row][col-1]
    
    # Return the result
    return bell[n][0]
