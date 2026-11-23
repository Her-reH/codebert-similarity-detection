def coin_change(coins, num_coins, target):
    # Create a list to store the number of ways to make each amount
    dp = [0] * (target + 1)
    # There's one way to make amount 0: using no coins
    dp[0] = 1
    # Iterate through each coin and update the dp array
    for coin in coins:
        for amount in range(coin, target + 1):
            dp[amount] += dp[amount - coin]
    # Return the number of ways to make the target amount
    return dp[target]
