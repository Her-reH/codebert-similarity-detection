def coin_change(coins, num_coins, target):
    dp = [[0] * num_coins for _ in range(target + 1)]
    
    for j in range(num_coins):
        dp[0][j] = 1
    
    for i in range(1, target + 1):
        for j in range(num_coins):
            include = dp[i - coins[j]][j] if i - coins[j] >= 0 else 0
            exclude = dp[i][j - 1] if j >= 1 else 0
            dp[i][j] = include + exclude
    
    return dp[target][num_coins - 1]
