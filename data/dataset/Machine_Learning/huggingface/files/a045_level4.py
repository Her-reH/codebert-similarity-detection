def lps(s):
    n = len(s)
    # Initialize the DP table
    dp = [[0 for _ in range(n)] for _ in range(n)]
    
    # Fill the diagonal with 1s (single character palindromes)
    for i in range(n):
        dp[i][i] = 1
    
    # Iterate over substring lengths
    for length in range(2, n + 1):
        # Iterate over starting indices
        for start in range(n - length + 1):
            end = start + length - 1
            # Check if characters match
            if s[start] == s[end]:
                if length == 2:
                    dp[start][end] = 2
                else:
                    dp[start][end] = dp[start + 1][end - 1] + 2
            else:
                dp[start][end] = max(dp[start][end - 1], dp[start + 1][end])
    
    # Return the result for the entire string
    return dp[0][n - 1]
