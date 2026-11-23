def longest_palindromic_subsequence(s):  
    length = len(s)  
    dp = [[0 for _ in range(length)] for _ in range(length)]  
    for i in range(length):  
        dp[i][i] = 1  
    for sub_len in range(2, length + 1):  
        for start in range(length - sub_len + 1):  
            end = start + sub_len - 1  
            if s[start] == s[end] and sub_len == 2:  
                dp[start][end] = 2  
            elif s[start] == s[end]:  
                dp[start][end] = dp[start + 1][end - 1] + 2  
            else:  
                dp[start][end] = max(dp[start][end - 1], dp[start + 1][end])  
    return dp[0][length - 1]
