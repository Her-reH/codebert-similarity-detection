def no_of_subsequences(arr, k):
    n = len(arr)
    dp = [[0 for j in range(n + 1)] for i in range(k + 1)]
    
    for j in range(1, n + 1):
        for i in range(1, k + 1):
            dp[i][j] = dp[i][j - 1]
            if arr[j - 1] > 0 and arr[j - 1] <= i:
                dp[i][j] += dp[i // arr[j - 1]][j - 1] + 1
    
    return dp[k][n]
