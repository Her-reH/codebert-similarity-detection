def combination_mod_prime(n, k, prime):
    dp = [0 for _ in range(k+1)]
    dp[0] = 1
    for i in range(1, n+1):
        for j in range(min(i, k), 0, -1):
            dp[j] = (dp[j] + dp[j-1]) % prime
    return dp[k]
