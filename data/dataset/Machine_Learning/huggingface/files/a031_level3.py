def coin_change(S, m, n):
    # Initialize a table to store the number of ways to make change
    table = [[0 for x in range(m)] for x in range(n+1)]
    
    # Base case: There's one way to make change for 0 amount
    for i in range(m):
        table[0][i] = 1
    
    # Fill the table using dynamic programming
    for i in range(1, n+1):
        for j in range(m):
            # Include the coin S[j] if it's possible
            x = table[i - S[j]][j] if i-S[j] >= 0 else 0
            # Exclude the coin S[j] and use previous results
            y = table[i][j-1] if j >= 1 else 0
            # Total ways is the sum of including and excluding the coin
            table[i][j] = x + y
    
    # Return the number of ways to make change for amount n
    return table[n][m-1]
