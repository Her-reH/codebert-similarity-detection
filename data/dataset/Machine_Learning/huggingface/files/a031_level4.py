def coin_change(S, m, n):
    # Initialize the table with zeros
    table = [[0 for x in range(m)] for x in range(n+1)]
    
    # Fill the first row with 1s
    for i in range(m):
        table[0][i] = 1
    
    # Fill the rest of the table
    for j in range(m):
        for i in range(1, n+1):
            # Calculate x and y
            x = table[i - S[j]][j] if i - S[j] >= 0 else 0
            y = table[i][j - 1] if j >= 1 else 0
            # Update the table
            table[i][j] = x + y
    
    # Return the result
    return table[n][m - 1]
