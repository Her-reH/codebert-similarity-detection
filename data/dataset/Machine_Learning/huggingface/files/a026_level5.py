def longest_subseq_with_diff_one(arr, n):
    dp = [1] * n
    for i in range(n):
        j = 0
        while j < i:
            if abs(arr[i] - arr[j]) == 1:
                dp[i] = max(dp[i], dp[j] + 1)
            j += 1
    result = max(dp) if dp else 1
    return result
