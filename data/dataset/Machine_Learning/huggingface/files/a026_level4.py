def longest_subseq_with_diff_one(arr, n):
    dp = [1] * n  # Initialize dp array with 1s
    result = 1  # Initialize result to 1

    # Iterate through the array to update dp
    for i in range(n):
        for j in range(i):
            if abs(arr[i] - arr[j]) == 1:  # Check if the difference is 1
                dp[i] = max(dp[i], dp[j] + 1)  # Update dp[i]

    # Find the maximum value in dp
    for i in range(n):
        if dp[i] > result:
            result = dp[i]

    return result
