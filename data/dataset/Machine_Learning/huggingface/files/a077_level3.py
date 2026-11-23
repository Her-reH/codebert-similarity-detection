def no_of_subsequences(arr, k):
    # Determine the length of the input array
    n = len(arr)
    
    # Initialize a DP table with dimensions (k+1) x (n+1)
    dp = [[0 for i in range(n + 1)] 
            for j in range(k + 1)]
    
    # Fill the DP table using dynamic programming
    for i in range(1, k + 1):
        for j in range(1, n + 1):
            # Carry over the previous result
            dp[i][j] = dp[i][j - 1]
            
            # Check if the current element can contribute to the subsequence
            if arr[j - 1] <= i and arr[j - 1] > 0:
                # Update the DP table with the new count
                dp[i][j] += dp[i // arr[j - 1]][j - 1] + 1
    
    # Return the final result from the DP table
    return dp[k][n]
