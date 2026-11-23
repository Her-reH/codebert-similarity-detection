def zigzag_pattern(n, k):
    """
    Calculate the zigzag pattern value using a dynamic programming approach.
    :param n: The first parameter
    :param k: The second parameter
    :return: The calculated value
    """
    # Base cases
    if n == 0 and k == 0:
        return 1
    if k == 0:
        return 0
    
    # Memoization to store intermediate results
    memo = {}
    
    def dp(n_val, k_val):
        if (n_val, k_val) in memo:
            return memo[(n_val, k_val)]
        
        if n_val == 0 and k_val == 0:
            memo[(n_val, k_val)] = 1
        elif k_val == 0:
            memo[(n_val, k_val)] = 0
        else:
            memo[(n_val, k_val)] = dp(n_val, k_val - 1) + dp(n_val - 1, n_val - k_val)
        
        return memo[(n_val, k_val)]
    
    return dp(n, k)
