def longest_subseq_with_diff_one(arr, n):
    # Initialize a list to store the length of the longest subsequence
    dp = [1 for i in range(n)]
    
    # Iterate through the array to find the longest subsequence
    for i in range(n):
        for j in range(i):
            # Check if the difference between elements is 1
            if ((arr[i] == arr[j] + 1) or (arr[i] == arr[j] - 1)):
                # Update the length of the subsequence
                dp[i] = max(dp[i], dp[j] + 1)
    
    # Find the maximum value in the dp list
    result = 1
    for i in range(n):
        if (result < dp[i]):
            result = dp[i]
    
    # Return the length of the longest subsequence
    return result
